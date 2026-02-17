"""
Unit tests for Scoring class
"""

import pytest
from src.scoring import Scoring
from src.card import Card

def test_calculate_small_value():
    """Test small (chica) value calculation"""
    cards = [
        Card('Oros', 1),
        Card('Copas', 2),
        Card('Espadas', 3),
        Card('Bastos', 4)
    ]
    value = Scoring.calculate_small_value(cards)
    assert value == 0  # (1+2+3+4) % 10 = 10 % 10 = 0

def test_calculate_big_value():
    """Test big (grande) value calculation"""
    cards = [
        Card('Oros', 5),
        Card('Copas', 6),
        Card('Espadas', 7),
        Card('Bastos', 2)
    ]
    value = Scoring.calculate_big_value(cards)
    assert value == 0  # (5+6+7+2) % 10 = 20 % 10 = 0

def test_calculate_pairs_no_pairs():
    """Test pairs with no matching cards"""
    cards = [
        Card('Oros', 1),
        Card('Copas', 2),
        Card('Espadas', 3),
        Card('Bastos', 4)
    ]
    pair_type, value = Scoring.calculate_pairs(cards)
    assert pair_type == 0
    assert value == 0

def test_calculate_pairs_one_pair():
    """Test pairs with one matching pair"""
    cards = [
        Card('Oros', 1),
        Card('Copas', 1),
        Card('Espadas', 3),
        Card('Bastos', 4)
    ]
    pair_type, value = Scoring.calculate_pairs(cards)
    assert pair_type == 1
    assert value == 10

def test_calculate_game_value():
    """Test game (juego) value"""
    cards = [
        Card('Oros', 10),  # 0
        Card('Copas', 7),
        Card('Espadas', 15),  # Should be 12? No, max 12
        Card('Bastos', 5)
    ]
    # Let's use valid cards
    cards = [
        Card('Oros', 10),  # 0
        Card('Copas', 7),
        Card('Espadas', 6),
        Card('Bastos', 5)
    ]
    value = Scoring.calculate_game(cards)
    assert value == 18  # 0+7+6+5 = 18