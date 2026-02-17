"""
Main game logic for LIMUS
"""

from src.deck import Deck
from src.player import Player
from src.ai import AI
from src.scoring import Scoring
from src.ui import GameUI
from config import Config

class MusGame:
    """Main game controller"""
    
    def __init__(self, config: Config):
        """Initialize the game"""
        self.config = config
        self.ui = GameUI(config)
        
        # Initialize players (1 human + 3 bots)
        self.players = [
            Player(0, "You", is_bot=False),
            Player(1, "Bot 1", is_bot=True),
            Player(2, "Bot 2", is_bot=True),
            Player(3, "Bot 3", is_bot=True)
        ]
        
        # Initialize AIs for bots
        self.ais = [None, AI(2), AI(2), AI(2)]
        
        # Game state
        self.deck = Deck()
        self.current_player = 0
        self.dealer = 0
        self.phase = Config.PHASE_MENU
        self.running = True
        self.round_count = 0
    
    def run(self):
        """Main game loop"""
        while self.running:
            if self.phase == Config.PHASE_MENU:
                self.show_menu()
            elif self.phase == Config.PHASE_CONFIG:
                self.show_config()
            elif self.phase == Config.PHASE_DEALING:
                self.deal_cards()
            elif self.phase == Config.PHASE_MUS:
                self.phase_mus()
            elif self.phase == Config.PHASE_RESULTS:
                self.show_results()
            
            self.ui.update()
    
    def show_menu(self):
        """Show main menu"""
        self.ui.draw_menu()
        # Handle menu selection
        selection = self.ui.get_input()
        if selection == 1:
            self.phase = Config.PHASE_DEALING
        elif selection == 3:
            self.running = False
    
    def show_config(self):
        """Show configuration screen"""
        self.ui.draw_config()
        self.phase = Config.PHASE_MENU
    
    def deal_cards(self):
        """Deal cards to all players"""
        self.deck.reset()
        self.deck.shuffle()
        
        # Deal 4 cards to each player
        for player in self.players:
            player.clear_hand()
            player.hand = self.deck.deal(self.config.CARDS_PER_HAND)
        
        self.phase = Config.PHASE_MUS
        self.round_count += 1
    
    def phase_mus(self):
        """Mus phase - decide whether to play"""
        # Check each player's decision
        for i, player in enumerate(self.players):
            if player.is_bot:
                wants_mus = self.ais[i].decide_mus(player.hand)
            else:
                self.ui.show_message(f"Your hand: {player.hand}")
                wants_mus = self.ui.get_yes_no_input("Do you want Mus?")
            
            if wants_mus:
                self.ui.show_message(f"{player.name} wants Mus!")
            else:
                self.ui.show_message(f"{player.name} passes Mus")
        
        self.phase = Config.PHASE_RESULTS
    
    def show_results(self):
        """Show round results"""
        self.ui.draw_results(self.players)
        self.phase = Config.PHASE_MENU