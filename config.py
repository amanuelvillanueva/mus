"""
Configuration for MUS Game. Spanish vasque card game
"""

class Config:
    """Game configuration"""
    
    # Screen settings
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    FPS = 30
    
    # Game settings
    MAX_POINTS = 40  # Points to win a game
    MAX_GAMES = 3    # Games to win the tournament
    NUM_PLAYERS = 4  # Always 4 players (2v2)
    CARDS_PER_HAND = 4
    
    # Speed settings
    DEFAULT_SPEED = 15
    
    # Colors (RGB)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    GRAY = (128, 128, 128)
    
    # Game phases
    PHASE_MENU = 0
    PHASE_CONFIG = 1
    PHASE_DEALING = 2
    PHASE_MUS = 3
    PHASE_SMALL = 4
    PHASE_BIG = 5
    PHASE_PAIRS = 6
    PHASE_GAME = 7
    PHASE_POINT = 8
    PHASE_RESULTS = 9
    
    # Card values for scoring
    CARD_VALUES = {
        '1': 1,   # As
        '2': 2,
        '3': 3,
        '4': 4,
        '5': 5,
        '6': 6,
        '7': 7,
        '10': 0,  # Sota (10)
        '11': 0,  # Caballo (11)
        '12': 0   # Rey (12)
    }
