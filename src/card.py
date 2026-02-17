"""
Card class for LIMUS (Spanish deck)
"""

class Card:
    """Represents a single card in a Spanish deck"""
    
    # Spanish suits
    SUITS = ['Oros', 'Copas', 'Espadas', 'Bastos']
    VALUES = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]
    
    # Spanish names
    VALUE_NAMES = {
        1: 'As',
        2: 'Dos',
        3: 'Tres',
        4: 'Cuatro',
        5: 'Cinco',
        6: 'Seis',
        7: 'Siete',
        10: 'Sota',
        11: 'Caballo',
        12: 'Rey'
    }
    
    def __init__(self, suit: str, value: int):
        """
        Initialize a card
        
        Args:
            suit: One of ['Oros', 'Copas', 'Espadas', 'Bastos']
            value: One of [1, 2, 3, 4, 5, 6, 7, 10, 11, 12]
        """
        if suit not in self.SUITS:
            raise ValueError(f"Invalid suit: {suit}")
        if value not in self.VALUES:
            raise ValueError(f"Invalid value: {value}")
        
        self.suit = suit
        self.value = value
    
    def __str__(self) -> str:
        """String representation"""
        return f"{self.VALUE_NAMES[self.value]} de {self.suit}"
    
    def __repr__(self) -> str:
        """Developer representation"""
        return f"Card({self.suit}, {self.value})"
    
    def __eq__(self, other) -> bool:
        """Check equality"""
        if not isinstance(other, Card):
            return False
        return self.suit == other.suit and self.value == other.value
    
    def get_score_value(self) -> int:
        """Get the numeric value for scoring (chica/grande)"""
        if self.value >= 10:
            return 0
        return self.value