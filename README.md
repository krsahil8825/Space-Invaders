# Space Invaders

A simple Space Invaders clone built with Python and Pygame.

## Requirements

- Python 3.13 or newer
- [pygame](https://www.pygame.org/) 2.6.1 or newer

## Installation

```bash
git clone https://github.com/your-username/Space-Invaders.git
cd Space-Invaders
pip install pygame
```

If you use [uv](https://docs.astral.sh/uv/), run `uv sync` instead.

## Running the Game

```bash
cd src
python main.py
```

## Controls

| Action    | Input                      |
| --------- | -------------------------- |
| Move left | Left arrow                 |
| Move right| Right arrow                |
| Shoot     | Space or left mouse button |
| Pause     | P or the Pause button      |

## Gameplay

Destroy the enemies before they reach your ship. If any enemy drops below the
game-over line, the game ends. Every 10 points brings a new level, and enemies
get faster and more numerous as you progress.

## Project Structure

```
Space-Invaders/
├── assets/          Sprites and sound effects
├── src/
│   ├── main.py      Entry point
│   ├── game.py      Game loop and state management
│   ├── entities.py  Player, enemies, and bullets
│   ├── ui.py        Buttons and menus
│   ├── settings.py  Constants (screen size, speeds, colors)
│   └── assets.py    Asset loading
├── pyproject.toml
└── SpaceInvaders.spec
```

## Building a Windows Executable

```bash
pip install pyinstaller
pyinstaller SpaceInvaders.spec
```

The executable is written to `dist/`. A GitHub Actions workflow
(`.github/workflows/build.yml`) can also build `SpaceInvaders.exe` and attach
it to a release.
