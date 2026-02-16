"""
Deck class for LIMUS (Spanish 40-card deck)
"""

import random
from src.card import Card

class Deck:
    """Represents a Spanish deck (40 cards)"""
    
    def __init__(self):
        """Initialize a full Spanish deck"""
        self.cards = []
        self._create_deck()
    
    def _create_deck(self):
        """Create a full deck of 40 cards"""
        self.cards = []
        for suit in Card.SUITS:
            for value in Card.VALUES:
                self.cards.append(Card(suit, value))
    
    def shuffle(self):
        """Shuffle the deck"""
        random.shuffle(self.cards)
    
    def deal(self, num_cards: int) -> list:
        """
        Deal cards from the deck
        
        Args:
            num_cards: Number of cards to deal
            
        Returns:
            List of cards dealt
        """
        if len(self.cards) < num_cards:
            raise ValueError("Not enough cards in deck")
        
        dealt = self.cards[:num_cards]
        self.cards = self.cards[num_cards:]
        return dealt
    
    def reset(self):
        """Reset the deck to full"""
        self._create_deck()
    
    def __len__(self) -> int:
        """Return number of cards in deck"""
        return len(self.cards)
    
    def __repr__(self) -> str:
        """Developer representation"""
        return f"Deck({len(self.cards)} cards)"