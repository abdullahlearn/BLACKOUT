# Development Log

## Day 1, Wed 9 Dec 2026
**Goal:** Set up the environment and open the first Pygame window.

- Verified Python, Git, and VS Code; created the project folder and `venv`.
- `pip install pygame` failed to build, so I installed `pygame-ce` (same `import pygame`).
- Wrote `main.py`: an 800x600 window titled "BLACKOUT" that closes after 3 seconds.
- Added `.gitignore`, `requirements.txt`, and published the public repo from VS Code.
- **Learned:** what a venv is, that `set_mode()` returns a surface, and wheel vs source installs.
- **Problem:** PowerShell opened the activation script instead of running it. Fixed with `.\venv\Scripts\Activate.ps1`.

## Day 2 - Thu 10 Dec 2026
- Built the game loop with three steps: events, update, draw.
- Added a Clock capped at 60 FPS using clock.tick(FPS).
- Window now closes cleanly with the X button and the ESC key.
- Added a live FPS and frame counter to the title bar (f-string + set_caption).
- Experiments: FPS 10 made the counter very slow; FPS 144 reached about (your number);
  clock.tick() with no cap jumped to about (your number) FPS;
  removing event.get() made the window freeze and stop responding to X.
- Learned: without a loop the program ends instantly and the window disappears;
  without clock.tick() the game speed depends on the computer.


- Next: Day 3, screen coordinates, colors, drawing shapes, player square.
