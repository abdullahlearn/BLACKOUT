# Development Log

## Day 1, Wed 9 Dec 2026
**Goal:** Set up the environment and open the first Pygame window.

- Verified Python, Git, and VS Code; created the project folder and `venv`.
- `pip install pygame` failed to build, so I installed `pygame-ce` (same `import pygame`).
- Wrote `main.py`: an 800x600 window titled "BLACKOUT" that closes after 3 seconds.
- Added `.gitignore`, `requirements.txt`, and published the public repo from VS Code.
- **Learned:** what a venv is, that `set_mode()` returns a surface, and wheel vs source installs.
- **Problem:** PowerShell opened the activation script instead of running it. Fixed with `.\venv\Scripts\Activate.ps1`.

**Next:** Day 2, the game loop and frame-rate clock.
