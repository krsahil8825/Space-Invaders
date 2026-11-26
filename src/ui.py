import pygame

from settings import WHITE


class Button:
    def __init__(
        self,
        rect,
        text,
        font,
        color=(0, 200, 0),
        hover_color=(0, 150, 0),
        text_color=WHITE,
    ):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color

    def draw(self, surface):
        mx, my = pygame.mouse.get_pos()
        is_hover = self.rect.collidepoint(mx, my)
        pygame.draw.rect(
            surface,
            self.hover_color if is_hover else self.color,
            self.rect,
            border_radius=8,
        )
        txt = self.font.render(self.text, True, self.text_color)
        tw, th = txt.get_size()
        surface.blit(
            txt,
            (
                self.rect.x + (self.rect.w - tw) // 2,
                self.rect.y + (self.rect.h - th) // 2,
            ),
        )

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False
