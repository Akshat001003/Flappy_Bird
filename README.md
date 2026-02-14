# Flappy Bird (Pygame)

A Flappy Bird clone built using **Python** and **Pygame**.

## Features

* Smooth bird physics and animation
* Infinite scrolling ground
* Random pipe generation
* Score system
* Game Over screen
* Restart with **Enter**
* Start game with **Enter**

## Controls

| Key          | Action          |
| ------------ | --------------- |
| Enter        | Start / Restart |
| Space        | Flap            |
| Close Window | Exit            |

## Project Structure

```
Flappy_Bird/
│
├── game.py
├── bird.py
├── pipe.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── assets/
    ├── bg.png
    ├── ground.png
    ├── birdup.png
    ├── birddown.png
    ├── pipeup.png
    ├── pipedown.png
    └── font.ttf
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/flappy-bird-pygame.git
cd flappy-bird-pygame
```

2. Create virtual environment

```bash
python -m venv myenv
source myenv/bin/activate   # Linux/Mac
myenv\Scripts\activate      # Windows
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Game

```bash
python game.py
```

## Requirements

* Python 3.10+
* Pygame

## Future Improvements

* Bird rotation physics
* Sound effects
* High score saving
* Start screen animation

---

## License

This project is for educational purposes.
