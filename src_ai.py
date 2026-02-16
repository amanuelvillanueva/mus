"""
AI system for LIMUS bot players
"""

import random
from src.scoring import Scoring

class AI:
    """Handles AI decisions for bot players"""
    
    def __init__(self, difficulty: int = 1):
        """
        Initialize AI
        
        Args:
            difficulty: 1=Easy, 2=Medium, 3=Hard
        """
        self.difficulty = max(1, min(3, difficulty))
    
    def decide_mus(self, hand: list) -> bool:
        """
        Decide whether to call 'Mus' (all cards equal or less than 5)
        
        Args:
            hand: Player's cards
            
        Returns:
            True to call Mus, False to pass
        """
        # Check if hand qualifies for Mus
        is_mus = all(card.value <= 5 for card in hand)
        
        if not is_mus:
            return False
        
        # Random decision based on difficulty
        threshold = 0.5 + (self.difficulty * 0.1)
        return random.random() < threshold
    
    def decide_discard(self, hand: list) -> list:
        """
        Decide which cards to discard and how many
        
        Args:
            hand: Player's cards
            
        Returns:
            List of cards to discard
        """
        # Evaluate hand quality
        small_val = Scoring.calculate_small_value(hand)
        big_val = Scoring.calculate_big_value(hand)
        game_val = Scoring.calculate_game(hand)
        pairs_type, pairs_val = Scoring.calculate_pairs(hand)
        
        hand_score = small_val + big_val + game_val + pairs_val
        
        # Decide number of discards based on hand quality
        if hand_score > 60:
            num_discard = 0  # Keep all
        elif hand_score > 40:
            num_discard = 1
        elif hand_score > 20:
            num_discard = 2
        else:
            num_discard = 3
        
        # Sort by value (keep best, discard worst)
        sorted_hand = sorted(hand, key=lambda c: c.value)
        discard = sorted_hand[:num_discard]
        
        return discard
    
    def decide_bet(self, hand: list, phase: str) -> str:
        """
        Decide betting action
        
        Args:
            hand: Player's cards
            phase: 'small', 'big', 'pairs', 'game', 'point'
            
        Returns:
            Action: 'pass', 'bet', 'raise', 'call'
        """
        # Calculate hand strength for this phase
        if phase == 'small':
            value = Scoring.calculate_small_value(hand)
            strength = (10 - value) / 10  # Lower is better for small
        elif phase == 'big':
            value = Scoring.calculate_big_value(hand)
            strength = value / 10  # Higher is better for big
        elif phase == 'pairs':
            pair_type, pair_val = Scoring.calculate_pairs(hand)
            strength = pair_type / 3  # 0-3 range
        elif phase == 'game':
            value = Scoring.calculate_game(hand)
            strength = value / 31  # Closer to 31 is better
        else:
            strength = 0.5
        
        # Decision based on strength and difficulty
        threshold = 0.3 + (self.difficulty * 0.15)
        
        if strength > threshold + 0.3:
            return 'raise'
        elif strength > threshold:
            return 'bet'
        elif strength > threshold - 0.2:
            return 'call'
        else:
            return 'pass'