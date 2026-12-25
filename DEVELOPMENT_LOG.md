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
- Experiments: FPS 10 made the counter very slow; FPS 144 reached about;
  clock.tick() with no cap jumped to about (your number) FPS;
  Removing event.get() made the window freeze and stop responding to X.
- Learned: without a loop the program ends instantly, and the window disappears;
  without clock.tick(), the game speed depends on the computer.

## Day 3: Fri 11 Dec 2026

- Learned screen coordinates: (0, 0) is the top-left and y increases downward
- Defined RGB colors as named variables 
- Drew shapes with pygame.draw.rect, circle, and line
- Noticed rect uses the top-left corner while circle uses the centre
- Experimented with positions, sizes, and drawing order 
- Created player_x, player_y, and player_size and drew the player square
- Centered the square on screen 


## Day 4, Sat 12 Dec 2026

- Added `player_speed` variable to control movement in one place
- Used `pygame.key.get_pressed()` to read held keys each frame
- Added WASD and arrow key movement in all four directions
- Added screen boundary clamping using `player_size`
- Fixed `clock.tick(FPS)` and set FPS to 60
- Learned indentation decides what sits inside the loop
- Known issue: diagonal movement is faster; fix on Day 5 with `Vector2`
- - Next: Day 5 (Mon 14 Dec), vectors and delta time

## Day 5, Mon 14 Dec 2026

- Learned what a vector is: a pair of numbers (x, y) giving a direction and a length
- Used pygame.math.Vector2 in a test file: length() and normalize()
- Found the cause of the diagonal bug: Vector2(1, 1) has length about 1.414, so diagonal moves are about 41% faster
- Learned normalize() crashes on Vector2(0, 0), so only normalize when the length is above 0
- Learned the idea of delta time (dt): speed in pixels per second instead of per frame

## Day 6, Tue 15 Dec 2026

- Normalised the direction vector so diagonal movement is no longer faster
- Added delta time (`dt`), so speed is now in pixels per second
- Switched the player position to a `Vector2`
- Learned functions: parameters, return values and local scope
- Tested scope in `functions_test.py`: rebinding a variable inside a function only changes a local copy, while changing `.x`/`.y` of a `Vector2` changes the real object
- Split the game loop into `handle_events()`, `update(dt, player_pos)` and `draw(player_pos)`
- `handle_events()` returns `True`/`False` to tell the loop whether to keep running
- Game behaves the same as before the refactor

## Day 7, Wed 16 Dec
- Learned classes, objects, `__init__`, `self`, attributes and methods (practice in `class_test.py`)
- Created a `Player` class holding position, size, speed and colour
- Moved movement into `Player.update(dt)` and drawing into `Player.draw(screen)`
- Kept normalised diagonal movement, delta time and screen clamping
- Game behaves the same as Day 6, but the code is now organised around an object

## Day 8, Thu 17 Dec
- Created settings.py and moved all constants into it
- Moved Player class into player.py
- main.py now imports from settings and player
- Game behaves exactly as before

## Day 9, Fri 18 Dec 2026
- Added TILE_SIZE, FLOOR_COLOR and WALL_COLOR to settings.py
- Changed window height to 520 so the map fits 13 rows of 40 px tiles
- Created tilemap.py with LEVEL_1 as a list of strings ('#' wall, '.' floor)
- Built TileMap class that converts the layout into floor and wall rectangles once
- Used enumerate() in nested loops to turn grid positions into pixel positions
- Drew floors and walls each frame, with the player drawn on top
- Player still walks through walls; collision comes on Day 10

## Day 10, Sat 19 Dec 2026

- Added player-wall collision using pygame.Rect and colliderect()
- Player now keeps both a float position (pos) and a rect for collision and drawing
- Moved X and Y separately, fixing overlaps after each axis, which gives wall sliding
- Collision fix: snap the rect edge to the wall edge based on movement direction
- player.update() now takes the wall list: update(dt, walls)
- Tested all walls from every side, diagonal sliding, and 2-tile gaps; all work
- Screen-edge clamp kept as a safety net

## Day 11, Mon 21 Dec 2026
- Review day: first milestone
- Fixed wall tunnelling by capping `dt` with `MAX_DT`
- Restored ESC to quit, and checked that the X button still works
- Removed unused colours and the day number from the window title
- Saved requirements.txt as UTF-8

## Day 12, Tue 22 Dec 2026

- Expanded LEVEL_1 to a 40x26 tile facility
- Added camera.py with a Camera class that follows the player
- Camera stops at the map edges
- Drawing now uses camera offset; collision still uses map positions
- Player is now kept inside the map instead of the window

## Day 13, Thu 24 Dec 2026
- Added drive.py with a DataDrive class
- Placed the data drive in the bottom-right room
- Picking it up hides it and updates the window title

## Day 14, Thu 24 Dec 2026
- Added extraction.py with an ExtractionPoint class
- Exit shows as a red outline until the drive is collected, then solid green
- Mission completes only when the player reaches the exit with the drive
- Game freezes on mission complete

## Day 15, Fri 25 Dec 2026
- Added hud.py with a HUD class for on-screen text
- Learned that font.render() makes an image and blit() draws it
- HUD shows the current objective at the top
- Added timed messages for the start, drive pickup and locked exit
- Added a Mission Complete screen
- Removed status text from the window title
