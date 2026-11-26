import os
import sys

import pygame
from pygame import mixer


def resource_path(relative_path: str) -> str:
    """Return absolute path to resource, works for dev and for PyInstaller bundled app."""
    # When bundled by PyInstaller, resources are extracted to _MEIPASS
    if getattr(sys, "_MEIPASS", None):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    return os.path.join(base_path, "assets", relative_path)


def load_assets():
    assets = {}
    try:
        assets["background"] = pygame.image.load(
            resource_path("background.png")
        ).convert()
        assets["player"] = pygame.image.load(
            resource_path("player.png")
        ).convert_alpha()
        assets["enemy"] = pygame.image.load(resource_path("enemy.png")).convert_alpha()
        assets["bullet"] = pygame.image.load(
            resource_path("bullet.png")
        ).convert_alpha()
        assets["icon"] = pygame.image.load(resource_path("ufo.png")).convert_alpha()
    except Exception as e:
        print("Warning: some images failed to load:", e)
        # Create fallback surfaces to avoid crashes
        assets["background"] = pygame.Surface((800, 600))
        assets["background"].fill((10, 10, 30))
        fallback = pygame.Surface((64, 64))
        fallback.fill((200, 200, 200))
        assets["player"] = fallback.copy()
        assets["enemy"] = fallback.copy()
        assets["bullet"] = pygame.Surface((8, 16))
        assets["bullet"].fill((255, 200, 0))
        assets["icon"] = fallback.copy()

    # Sounds
    try:
        mixer.init()
        mixer.music.load(resource_path("background.wav"))
        assets["laser"] = mixer.Sound(resource_path("laser.wav"))
        assets["explosion"] = mixer.Sound(resource_path("explosion.wav"))
    except Exception as e:
        print("Warning: some sounds failed to load:", e)
        assets["laser"] = None
        assets["explosion"] = None

    return assets

    return assets
