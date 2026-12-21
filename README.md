
<img width="900" height="440" alt="banner" src="https://github.com/user-attachments/assets/1e4c7fb0-932c-46ea-9ba4-4c56cae9b4f9" />




<div align="center">

<img src="banner.svg" alt="BLACKOUT: animated stealth scene" width="100%">

**A 2D top-down stealth infiltration game, built from scratch in Python and Pygame.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pygame CE](https://img.shields.io/badge/Pygame--CE-game%20engine-2ea44f)
![Status](https://img.shields.io/badge/status-in%20development-orange)
![Progress](https://img.shields.io/badge/progress-Day%2010%20of%2046-blue)

[The Mission](#the-mission) · [Features](#features) · [Play It](#play-it) · [Roadmap](#roadmap) · [Dev Log](DEVELOPMENT_LOG.md)

</div>

---

## The Mission

You are alone, unarmed, and the lights are on. Guards sweep the corridors with vision cones. Cameras watch every angle. Steal the classified data drive, reach extraction, and do it without being seen. One mistake sets off the alarm, and the whole facility hunts you down.

## Features

| ✅ Working now | 🔒 Coming soon |
|---|---|
| Smooth 60 FPS game loop | Large facility map with follow camera |
| WASD and arrow-key movement | The data drive and extraction point |
| Same speed in every direction | Guards with patrol routes |
| Level built from a text tile map | Vision cones and line of sight |
| Wall collision with sliding | Detection meter and guard AI |
| Clean, modular code | Cameras, alarm, and multiple levels |

## Roadmap

<details>
<summary><b>Click to see all 8 stages</b></summary>

<br>

| Stage | Focus | Status |
|---|---|---|
| 1. Foundations | Window, game loop, drawing, input | ✅ Done |
| 2. Player and structure | Vectors, classes, modules, tile map, collision | ✅ Done |
| 3. Facility and mission | Bigger map, objective, extraction, HUD | 🔜 Next |
| 4. Guards and vision | Patrols, field of view, line of sight | ⬜ Planned |
| 5. Detection and AI | Detection meter, guard states, alarm | ⬜ Planned |
| 6. Cameras and game flow | Cameras, menus, JSON levels | ⬜ Planned |
| 7. Levels and polish | Level progression, difficulty | ⬜ Planned |
| 8. Release | Testing, docs, v1.0 | ⬜ Planned |

</details>

## Project Structure

<details>
<summary><b>Click to see the files</b></summary>

<br>

```text
BLACKOUT/
├── main.py              game loop: events, update, draw
├── player.py            Player class: movement and wall collision
├── tilemap.py           TileMap class and level layouts
├── settings.py          all game constants
├── requirements.txt     dependencies
└── DEVELOPMENT_LOG.md   day-by-day record
```

</details>

## Built in Public

BLACKOUT is being built in **46 daily sessions** (9 Dec 2026 to 30 Jan 2027), with every step committed to this repo. Read the journey in [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md).

---

<div align="center">

⭐ **Star the repo to follow along as BLACKOUT comes together.**

<sub>All graphics are simple shapes on purpose. The focus is gameplay and clean code.</sub>

</div>
