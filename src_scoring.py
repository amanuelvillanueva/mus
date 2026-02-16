"""
Scoring system for LIMUS (MUS)

Scoring rules:
- CHICA (Small): Lowest sum of cards (1-7 valued)
- GRANDE (Big): Highest sum of cards (1-7 valued)
- PARES (Pairs): Matching values
- JUEGO (Game): Sum closest to 31
- PUNTO (Point): Various conditions
"""

class Scoring:
    """Handles all scoring calculations for LIMUS"""
    
    @staticmethod
    def calculate_small_value(cards: list) -> int:
        """
        Calculate CHICA (Small) value
        Lowest sum of card values (1-7)
        Cards 10+ count as 0
        
        Args:
            cards: List of Card objects
            
        Returns:
            Sum value (0-28)
        """
        total = 0
        for card in cards:
            if card.value < 10:
                total += card.value
        return total % 10  # Chica is mod 10
    
    @staticmethod
    def calculate_big_value(cards: list) -> int:
        """
        Calculate GRANDE (Big) value
        Highest sum of card values (1-7)
        
        Args:
            cards: List of Card objects
            
        Returns:
            Sum value (0-28)
        """
        total = 0
        for card in cards:
            if card.value < 10:
                total += card.value
        return total % 10  # Grande is mod 10
    
    @staticmethod
    def calculate_pairs(cards: list) -> tuple:
        """
        Calculate PARES (Pairs)
        Returns best pair combination
        
        Args:
            cards: List of Card objects
            
        Returns:
            Tuple (pair_type, value) where:
            - 0: No pairs
            - 1: One pair (Medias)
            - 2: Two pairs (Duples)
            - 3: Three of a kind (Triples)
        """
        # Count card values
        value_counts = {}
        for card in cards:
            val = card.value
            value_counts[val] = value_counts.get(val, 0) + 1
        
        # Find best combination
        three_kind = any(count == 3 for count in value_counts.values())
        pair_count = sum(1 for count in value_counts.values() if count == 2)
        
        if three_kind:
            return (3, 30)  # Triples
        elif pair_count == 2:
            return (2, 20)  # Duples (two pairs)
        elif pair_count == 1:
            return (1, 10)  # Medias (one pair)
        else:
            return (0, 0)   # No pairs
    
    @staticmethod
    def calculate_game(cards: list) -> int:
        """
        Calculate JUEGO (Game)
        Sum closest to 31
        
        Args:
            cards: List of Card objects
            
        Returns:
            Value (0-31)
        """
        total = 0
        for card in cards:
            if card.value < 10:
                total += card.value
            # Cards 10+ don't count
        
        return min(total, 31)
    
    @staticmethod
    def compare_small(cards1: list, cards2: list) -> int:
        """
        Compare CHICA values
        
        Returns:
            -1: Player 1 loses
             0: Tie
             1: Player 1 wins
        """
        val1 = Scoring.calculate_small_value(cards1)
        val2 = Scoring.calculate_small_value(cards2)
        
        if val1 < val2:
            return 1
        elif val1 > val2:
            return -1
        else:
            return 0
    
    @staticmethod
    def compare_big(cards1: list, cards2: list) -> int:
        """
        Compare GRANDE values
        
        Returns:
            -1: Player 1 loses
             0: Tie
             1: Player 1 wins
        """
        val1 = Scoring.calculate_big_value(cards1)
        val2 = Scoring.calculate_big_value(cards2)
        
        if val1 > val2:
            return 1
        elif val1 < val2:
            return -1
        else:
            return 0
    
    @staticmethod
    def compare_game(cards1: list, cards2: list) -> int:
        """
        Compare JUEGO values (closest to 31)
        
        Returns:
            -1: Player 1 loses
             0: Tie
             1: Player 1 wins
        """
        val1 = Scoring.calculate_game(cards1)
        val2 = Scoring.calculate_game(cards2)
        
        if val1 > val2:
            return 1
        elif val1 < val2:
            return -1
        else:
            return 0