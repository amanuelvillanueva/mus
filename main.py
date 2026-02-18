# Main entry point for MUS game

from src.game import MusGame
from config import Config

def main():
    """Initialize and run the MUS game"""
    config = Config()
    game = MusGame(config)
    game.run()

if __name__ == '__main__':
    main()