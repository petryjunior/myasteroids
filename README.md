# Asteroids (current state)

This repo contains a small pygame-based Asteroids-like demo. The entry point is `main.py`, which boots pygame, wires up sprite groups, and runs a loop that updates every sprite, renders the scene, and checks for collisions. All moving objects inherit from `CircleShape`, while `Player`, `Asteroid`, and `Shot` implement their own `draw()` / `update()` logic.

## Running the game
1. Run `python main.py`. The script creates the player, asteroid field, and shot groups, initializes the window, and starts the infinite loop that blits sprites and processes input.
2. Close the window or let the player lose all lives to exit. When lives hit zero, a “Game over” message displays for two seconds before the process exits.

## How the gameplay loop works
- **Player controls (`player.py`)** – left/right arrows rotate, up/down accelerate forward or backward, and space fires. Movement and rotation scale by the frame delta time (`dt`) so speeds stay consistent across frame rates.
- **Shots (`shot.py`)** – when the player fires, a new `Shot` inherits the player’s rotation and travels in that direction at `PLAYER_SHOOT_SPEED`. Shots draw as small white circles.
- **Asteroids (`asteroid.py`)** – they travel at a fixed velocity, draw themselves with random RGB colors, and split into three smaller asteroids when hit by a shot (as long as the radius is larger than `ASTEROID_MIN_RADIUS`).
- **Asteroid spawning (`asteroidfield.py`)** – `AsteroidField.update()` increases a timer and spawns a new asteroid once it exceeds `ASTEROID_SPAWN_RATE_SECONDS`. New asteroids appear along a random screen edge with a speed between 40 and 100 px/s and a random rotation offset.
- **Collisions and scoring (`main.py`)** – hitting an asteroid adds 10 points, calls `split()`, and kills the shot. When score equals `100 * level`, the `level` counter increments. If an asteroid hits the player, lives decrease by one and the colliding asteroid is destroyed; the game exits after three player deaths (default).

## Tweaking gameplay parameters
All adjustable values live in `constants.py`. Update these to change the feel of the game:

| Constant | What it affects |
| --- | --- |
| `SCREEN_WIDTH`, `SCREEN_HEIGHT` | Window size; used for screen setup and asteroid spawn placements. |
| `PLAYER_RADIUS`, `LINE_WIDTH` | Player triangle size and how strongly circles/strokes are drawn across sprites. |
| `PLAYER_TURN_SPEED`, `PLAYER_SPEED` | How fast the player rotates and moves in `Player.rotate()`/`Player.move()`. |
| `PLAYER_SHOOT_SPEED`, `PLAYER_SHOOT_COOLDOWN_SECONDS`, `SHOT_RADIUS` | Shot velocity, firing cadence, and visual size. |
| `ASTEROID_MIN_RADIUS`, `ASTEROID_MAX_RADIUS`, `ASTEROID_KINDS` | Initial asteroid sizes and how small they can get after splits. |
| `ASTEROID_SPAWN_RATE_SECONDS` | How often `AsteroidField` spawns a new asteroid. |

To adjust scoring, level pacing, or lives, edit the constants inside `main.py` (`score += 10`, `if score == 100 * level`, `if lives <= 0`, `lives = 3`, etc.).

## Files to edit for specific behavior
- `player.py` – player's input, cooldown, movement, and shooting logic.
- `shot.py` – bullet rendering/motion.
- `asteroid.py` – asteroid appearance, velocity updates, and splitting behavior.
- `asteroidfield.py` – spawn rate, spawn edges, and initial asteroid velocity.
- `constants.py` – tunable numeric parameters (speeds, sizes, spawn timings).
- `main.py` – main loop, collision handling, scoring, and level/lives bookkeeping.

After editing, re-run `python main.py` to test the changes.

