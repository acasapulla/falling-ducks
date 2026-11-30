# Falling Ducks

A click-based arcade game built in Python with Pygame. Ducks fall from the sky, and you click them to score. Click a bomb or let a duck hit the ground and you lose a life. The game runs until you're out of lives.

![Gameplay](docs/screenshots/gameplay.png)

Built as the final project for **CS 110 at Binghamton University (Fall 2025)** by a team of four. It was organized around the **Model-View-Controller (MVC)** pattern.

## How to Play

| Action | Result |
|---|---|
| Click a duck | +1 score |
| Click a bomb | −1 life |
| Duck hits the ground | −1 life |
| Lives reach 0 | Game over. Your final score is shown, with options to restart or quit |

## Running It

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python main.py
```

The game opens at your screen's full size.

## Project Structure

```
falling-ducks/
├── main.py            # Entry point: initializes Pygame and starts the controller
├── src/
│   ├── controller.py  # Game loop, state machine (menu → game → game over), scoring, collisions
│   ├── ducks.py       # Duck sprite: the target, falls at a random speed
│   ├── bombs.py       # Bomb sprite: the hazard, spawns at random intervals
│   ├── ground.py      # Ground: background on the menu, collision surface during play
│   ├── clouds.py      # Decorative clouds
│   └── button.py      # Reusable clickable button with hover highlighting
└── assets/            # Sprite images
```

**Key design points**
- **State machine:** the controller switches between `menu`, `game`, `gameover`, and `exit` states, and each has its own screen loop.
- **Sprite groups:** ducks and bombs are managed as `pygame.sprite.Group`s, with click detection and ground collision.
- **Randomized spawning:** spawn position, fall speed, and bomb timing are randomized so no two runs play the same.

## Design Process

Early screen designs compared with the finished game.

| Initial sketches | Final build |
|---|---|
| ![Initial sketch 1](docs/screenshots/intgui1.jpg) | ![Final screen 1](docs/screenshots/fingui1.jpg) |
| ![Initial sketch 2](docs/screenshots/intgui2.jpg) | ![Final screen 2](docs/screenshots/fingui2.jpg) |
| ![Initial sketch 3](docs/screenshots/intgui3.jpg) | ![Final screen 3](docs/screenshots/fingui3.jpg) |

## Acceptance Test Plan

| Test | Procedure | Expected Result |
|---|---|---|
| 1. Removing sprites | Start the game; click a duck, click a bomb, and let a sprite hit the ground | Each sprite is removed |
| 2. Buttons | Hover over and click Start, Restart, and Quit | Start opens the game (green on hover); Restart returns to play with score and lives reset (blue on hover); Quit closes the game (red on hover) |
| 3. Scoring | Start the game, click a duck, then let lives reach 0 | Score starts at 0, goes up by exactly 1 per duck, and the final score matches the in-game score |
| 4. Restart | Play to game over, restart, and play to game over again | Score and lives reset to 0 and 3, and the new final score replaces the old one |
| 5. Randomness | Start the game and watch spawns, then restart | Ducks and bombs appear at random positions and speeds, and differ between runs |

## Team

- Anthony Casapulla
- Hiroumi Shizuka
- James Gorman
- Thomas Kwiecien
