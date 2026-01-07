# Pogostick Game

A simple physics-based pogostick game built with Pygame.

## How to Play

- Move your mouse left/right to rotate the pogostick
- Land on platforms to bounce in the direction you're facing
- Press ESC to free/capture the mouse cursor

## Running the Game

### From Source
```bash
pip install pygame
python game.py
```

### From Executable
Simply double-click `PogostickGame.exe` (if available in releases)

## Building Executable

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "PogostickGame" game.py
```

The executable will be created in the `dist/` folder.
