<div align="center">

<img src="docs/icon.png" alt="Jumping Game" width="112" />

# Jumping Game in Python

**A small 2D platformer I am building to learn Python.**
A red square that you move and jump with the keyboard, with simple gravity inside a bordered window.

Python 3 · pygame-ce

</div>

## What it does

- Opens an 800 × 600 window that runs at 60 FPS.
- Moves a red square left and right with the arrow keys.
- Jumps with Space, only while the square stands on the ground.
- Gravity pulls the square back down, and the window borders keep it on screen.

## How to run

1. Install [Python 3](https://www.python.org/downloads/) (on Windows, tick **"Add python.exe to PATH"** during installation).
2. Install the pygame-ce library:
   ```
   py -m pip install pygame-ce
   ```
3. Download this repository and run the game:
   ```
   py jumper.py
   ```

## Controls

| Key | Action |
|---|---|
| Left / Right arrow | Move |
| Space | Jump |

## Built with

- Python 3.14
- [pygame-ce](https://pyga.me/)

## What I am learning

This is a learning project. See [ROADMAP.md](ROADMAP.md) for the path from Python basics to a 2D platformer.
