# mus
mus Spanish card game (vasque)
# LIMUS - Spanish Card Game (MUS)

**Reconstructed from original v0.51 (2011)**

A faithful recreation of the classic Spanish card game **MUS** (also known as LIMUS), originally developed as a Linux application using SDL graphics libraries.

## Features

- 🎴 **4-player team game** (2v2)
- 🤖 **AI opponents** with multiple difficulty levels
- 📊 **Complete MUS scoring system**:
  - Chica (Small cards)
  - Grande (Big cards)
  - Pares (Pairs)
  - Juego (Game/31)
  - Punto (Point)
- 🎮 **Cross-platform** (Windows, Linux, macOS)
- 🎨 **Modern UI** using Pygame

## Game Rules

### Overview
MUS is a traditional Spanish card game played with a 40-card Spanish deck (no 8s or 9s).

### Teams
- 4 players split into 2 teams (opposite players)
- Players 0&2 vs Players 1&3

### Card Values
- Aces (1): 1 point
- 2-7: Face value
- 10, 11 (Caballo), 12 (Rey): 0 points

### Phases
1. **Mus** - All players decide if they want to play
2. **Small (Chica)** - Lowest sum of cards (excluding 10+)
3. **Big (Grande)** - Highest sum of cards
4. **Pairs (Pares)** - Best card combinations
5. **Game (Juego)** - Sum closest to 31
6. **Point** - Various combinations

### Scoring
- Win a phase: 1 point
- Win a "Envido": 2-5 points depending on bet
- First team to 40 points wins the game
- First to win 3 games wins the tournament

## Installation

### Requirements
- Python 3.7+
- Pygame 2.5+

### Setup
```bash
# Clone repository
git clone https://github.com/amanuelvillanueva/mus.git
cd mus

# Install dependencies
pip install -r requirements.txt

# Run game
python main.py
```

## Project Structure

```
mus/
├── src/              # Source code
│   ├── card.py       # Card class
│   ├── deck.py       # Deck class
│   ├── player.py     # Player class
│   ├── ai.py         # AI logic
│   ├── game.py       # Game controller
│   ├── scoring.py    # Scoring system
│   └── ui.py         # User interface
├── tests/            # Unit tests
│   └── test_scoring.py
├── assets/           # Game assets
│   └── fonts/        # Font files
├── main.py           # Entry point
├── config.py         # Game configuration
└── requirements.txt  # Dependencies
