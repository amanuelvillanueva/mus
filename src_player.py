"""
Player class for LIMUS
"""

class Player:
    """Represents a player in LIMUS"""
    
    def __init__(self, player_id: int, name: str, is_bot: bool = False):
        """
        Initialize a player
        
        Args:
            player_id: 0-3 (player position)
            name: Player name
            is_bot: Whether this is a bot player
        """
        self.player_id = player_id
        self.name = name
        self.is_bot = is_bot
        self.hand = []
        self.points = 0
        self.games_won = 0
        self.team = player_id % 2  # 0=Team A, 1=Team B
    
    def add_card(self, card):
        """Add a card to player's hand"""
        self.hand.append(card)
    
    def remove_card(self, card):
        """Remove a card from player's hand"""
        if card in self.hand:
            self.hand.remove(card)
        else:
            raise ValueError(f"Card {card} not in hand")
    
    def has_card(self, card) -> bool:
        """Check if player has a card"""
        return card in self.hand
    
    def clear_hand(self):
        """Clear player's hand"""
        self.hand = []
    
    def reset_score(self):
        """Reset points but keep games won"""
        self.points = 0
    
    def add_points(self, points: int):
        """Add points to player's score"""
        self.points += points
    
    def win_game(self):
        """Player wins a game"""
        self.games_won += 1
        self.reset_score()
    
    def __str__(self) -> str:
        """String representation"""
        return f"{self.name} (Team {self.team})"
    
    def __repr__(self) -> str:
        """Developer representation"""
        return f"Player({self.player_id}, {self.name})"