import pygame
from pygame import mixer

from assets import load_assets
from entities import Bullet, Enemy, Player
from settings import (
    ENEMY_BASE_SPEED,
    ENEMY_MAX_COUNT,
    ENEMY_MAX_SPEED,
    ENEMY_START_COUNT,
    FIRE_COOLDOWN_MS,
    FPS,
    GAME_OVER_Y,
    HEIGHT,
    LEVEL_UP_SCORE,
    PLAYER_START_X,
    WHITE,
    WIDTH,
)
from ui import Button


class Game:
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Space Invaders")
        self.clock = pygame.time.Clock()

        self.assets = load_assets()
        try:
            pygame.display.set_icon(self.assets.get("icon"))
        except Exception:
            pass

        # Fonts
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 64)

        self.state = Game.MENU
        self.score = 0
        self.level = 1
        self.level_up_score = LEVEL_UP_SCORE

        self.player = Player(self.assets["player"])
        self.player_group = pygame.sprite.GroupSingle(self.player)
        self.bullets = pygame.sprite.Group()

        self.enemy_count = ENEMY_START_COUNT
        # Compute initial enemy speed according to the starting level
        self.enemy_speed = self.compute_enemy_speed(self.level)
        self.enemies = Enemy.spawn_many(
            self.assets["enemy"], self.enemy_count, self.enemy_speed
        )

        self.fire_cooldown = FIRE_COOLDOWN_MS
        self.last_shot = 0

        # UI Buttons
        self.play_button = Button((300, 300, 200, 50), "Play", self.font)
        self.quit_button = Button(
            (300, 360, 200, 50),
            "Quit",
            self.font,
            color=(200, 0, 0),
            hover_color=(150, 0, 0),
        )
        self.resume_button = Button((300, 300, 200, 50), "Resume", self.font)
        self.restart_button = Button((300, 300, 200, 50), "Restart", self.font)
        self.pause_rect = pygame.Rect(WIDTH - 110, 10, 100, 36)

        # Music
        try:
            mixer.music.play(-1)
        except Exception:
            pass

    def reset(self):
        self.score = 0
        self.level = 1
        self.level_up_score = LEVEL_UP_SCORE
        self.enemy_speed = self.compute_enemy_speed(self.level)
        self.enemy_count = ENEMY_START_COUNT
        self.player.rect.x = PLAYER_START_X
        self.bullets.empty()
        self.enemies = Enemy.spawn_many(
            self.assets["enemy"], self.enemy_count, self.enemy_speed
        )
        self.state = Game.PLAYING

    def level_up(self):
        """Make the game harder: faster enemies, and a slowly growing enemy count."""
        self.level += 1
        self.enemy_speed = self.compute_enemy_speed(self.level)
        if self.enemy_count < ENEMY_MAX_COUNT and self.level % 2 == 0:
            self.enemy_count += 1
        for e in self.enemies:
            e.speed = self.enemy_speed

    def refill_enemies(self):
        """Keep spawning new enemies until the screen holds enemy_count of them."""
        while len(self.enemies) < self.enemy_count:
            self.enemies.add(Enemy.spawn_one(self.assets["enemy"], self.enemy_speed))

    def compute_enemy_speed(self, level):
        """Compute enemy speed using piecewise scaling:
        - Levels 1-3: slightly slower for early learning (playable start)
        - Levels 4-10: slow, steady increase (playable)
        - Levels 11-20: faster increase (difficult)
        - Levels 21+: aggressive increase (extreme)
        """
        if level <= 3:
            return max(ENEMY_BASE_SPEED * 0.8, 0.8)
        elif level <= 10:
            # gentle slope
            return min(ENEMY_BASE_SPEED + (level - 3) * 0.22, ENEMY_MAX_SPEED - 2)
        elif level <= 20:
            # noticeable increase
            return min(ENEMY_BASE_SPEED + 1.54 + (level - 10) * 0.35, ENEMY_MAX_SPEED)
        else:
            # extreme difficulty beyond level 20 (allows slight exceed of ENEMY_MAX_SPEED)
            return min(ENEMY_MAX_SPEED + (level - 20) * 0.5, ENEMY_MAX_SPEED + 8)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if self.state == Game.MENU:
                if self.play_button.is_clicked(event):
                    self.reset()
                if self.quit_button.is_clicked(event):
                    return False
            elif self.state == Game.PLAYING:
                if (
                    self.pause_rect.collidepoint(pygame.mouse.get_pos())
                    and event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):
                    self.state = Game.PAUSED
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        self.state = Game.PAUSED
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    pass
            elif self.state == Game.PAUSED:
                if self.resume_button.is_clicked(event):
                    self.state = Game.PLAYING
                if self.quit_button.is_clicked(event):
                    return False
            elif self.state == Game.GAME_OVER:
                if self.restart_button.is_clicked(event):
                    self.reset()
                if self.quit_button.is_clicked(event):
                    return False
        return True

    def shoot(self):
        now = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        mouse_pressed = pygame.mouse.get_pressed()
        clicked = mouse_pressed[0]
        if (
            keys[pygame.K_SPACE] or clicked
        ) and now - self.last_shot > self.fire_cooldown:
            # Spawn a bullet from player's center
            bx = (
                self.player.rect.x
                + (self.player.rect.width - self.assets["bullet"].get_width()) // 2
            )
            by = self.player.rect.y
            b = Bullet(self.assets["bullet"], bx, by)
            self.bullets.add(b)
            self.last_shot = now
            if self.assets.get("laser"):
                try:
                    self.assets["laser"].play()
                except Exception:
                    pass

    def update_enemies_group(self):
        # Update each enemy individually; each enemy now handles its own boundary collision
        self.enemies.update()

    def run_frame(self):
        self.screen.blit(self.assets["background"], (0, 0))

        if self.state == Game.MENU:
            title = self.big_font.render("SPACE INVADERS", True, WHITE)
            self.screen.blit(title, (220, 200))
            self.play_button.draw(self.screen)
            self.quit_button.draw(self.screen)

        elif self.state == Game.PLAYING:
            keys = pygame.key.get_pressed()
            self.player_group.update(keys)

            # Shooting
            self.shoot()

            # Update bullets
            self.bullets.update()

            # Update enemies
            self.update_enemies_group()

            # Collisions
            hits = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
            for _ in hits:
                self.score += 1
                if self.assets.get("explosion"):
                    try:
                        self.assets["explosion"].play()
                    except Exception:
                        pass

            # Level up
            if self.score >= self.level_up_score:
                self.level_up()
                self.level_up_score += LEVEL_UP_SCORE * self.level

            # Replace every enemy that died with a new one
            self.refill_enemies()

            # If any enemy reached player area -> game over
            for e in self.enemies:
                if e.rect.y > GAME_OVER_Y:
                    self.state = Game.GAME_OVER

            # Draw
            self.enemies.draw(self.screen)
            self.bullets.draw(self.screen)
            self.player_group.draw(self.screen)

            # HUD
            self.screen.blit(
                self.font.render(f"Score: {self.score}", True, WHITE), (10, 10)
            )
            self.screen.blit(
                self.font.render(f"Level: {self.level}", True, WHITE), (10, 40)
            )
            # Pause button
            pygame.draw.rect(
                self.screen, (120, 120, 120), self.pause_rect, border_radius=6
            )
            self.screen.blit(self.font.render("Pause", True, WHITE), (WIDTH - 90, 18))

        elif self.state == Game.PAUSED:
            title = self.big_font.render("PAUSED", True, WHITE)
            self.screen.blit(title, (300, 240))
            self.resume_button.draw(self.screen)
            self.quit_button.draw(self.screen)  # Exit button in pause menu

        elif self.state == Game.GAME_OVER:
            title = self.big_font.render("GAME OVER", True, WHITE)
            self.screen.blit(title, (240, 220))
            self.screen.blit(
                self.font.render(f"Score: {self.score}", True, WHITE), (350, 300)
            )
            self.restart_button.draw(self.screen)
            self.quit_button.draw(self.screen)

    def run(self):
        running = True
        while running:
            self.clock.tick(FPS)
            running = self.handle_events()
            self.run_frame()
            pygame.display.flip()
        pygame.quit()
