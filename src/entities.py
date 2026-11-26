import random

import pygame

from settings import (
    BULLET_SPEED,
    ENEMY_DROP,
    PLAYER_SPEED,
    PLAYER_START_X,
    PLAYER_START_Y,
    WIDTH,
)


class Player(pygame.sprite.Sprite):
    def __init__(self, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = PLAYER_START_X
        self.rect.y = PLAYER_START_Y
        self.speed = PLAYER_SPEED

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))


class Bullet(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = BULLET_SPEED

    def update(self):
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.kill()


class Enemy(pygame.sprite.Sprite):
    def __init__(self, image, x, y, speed):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = abs(speed)
        self.direction = 1
        self.drop = ENEMY_DROP

    def update(self):
        # Move enemy horizontally
        self.rect.x += int(self.speed * self.direction)
        # If this enemy hits the left border while moving left, clamp and reverse/drop
        if self.rect.x <= 0:
            self.rect.x = 0
            if self.direction < 0:
                self.reverse_and_drop()
        # If this enemy hits the right border while moving right, clamp and reverse/drop
        elif self.rect.x + self.rect.width >= WIDTH:
            self.rect.x = WIDTH - self.rect.width
            if self.direction > 0:
                self.reverse_and_drop()

    def reverse_and_drop(self):
        self.direction *= -1
        self.rect.y += self.drop

    @staticmethod
    def spawn_one(image, speed, min_y=50, max_y=150):
        x = random.randint(0, WIDTH - image.get_width())
        y = random.randint(min_y, max_y)
        return Enemy(image, x, y, speed)

    @staticmethod
    def spawn_many(image, count, speed, min_y=50, max_y=150):
        enemies = pygame.sprite.Group()
        for _ in range(count):
            enemies.add(Enemy.spawn_one(image, speed, min_y, max_y))
        return enemies
