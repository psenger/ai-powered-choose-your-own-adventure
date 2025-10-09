#!/usr/bin/env python3
"""
Quick test script to verify game functionality.
"""

from game import Game
from card import DefuseCard, ExplodingPythonCard


def test_game_setup():
    """Test game initialization and setup."""
    print("Testing game setup...")

    game = Game(["Alice", "Bob"])
    game.setup()

    # Check players created
    assert len(game.players) == 2, "Should have 2 players"
    assert game.players[0].name == "Alice", "First player should be Alice"
    assert game.players[1].name == "Bob", "Second player should be Bob"

    # Check each player has 1 Defuse
    for player in game.players:
        assert player.has_card_type(DefuseCard), f"{player.name} should start with a Defuse"
        defuse_count = len(player.get_cards_of_type(DefuseCard))
        assert defuse_count == 1, f"{player.name} should have exactly 1 Defuse"

    # Check deck has cards
    assert game.deck.size() > 0, "Deck should have cards"

    # Check there's exactly 1 Exploding Python in deck (num_players - 1)
    exploding_count = sum(1 for card in game.deck.cards if isinstance(card, ExplodingPythonCard))
    assert exploding_count == 1, f"Should have 1 Exploding Python for 2 players, found {exploding_count}"

    print("✅ Game setup test passed!")


def test_deck_operations():
    """Test deck shuffle, draw, and insert."""
    print("\nTesting deck operations...")

    from deck import Deck
    from card import SafeCard

    deck = Deck([SafeCard() for _ in range(10)])
    initial_size = deck.size()

    # Test draw
    card = deck.draw()
    assert card is not None, "Should draw a card"
    assert deck.size() == initial_size - 1, "Deck size should decrease"

    # Test insert
    deck.insert_at(0, card)
    assert deck.size() == initial_size, "Deck size should be restored"

    # Test peek
    top_cards = deck.peek(3)
    assert len(top_cards) == 3, "Should peek 3 cards"
    assert deck.size() == initial_size, "Peek shouldn't change deck size"

    print("✅ Deck operations test passed!")


def test_player_operations():
    """Test player hand management."""
    print("\nTesting player operations...")

    from player import Player
    from card import SafeCard, DefuseCard

    player = Player("TestPlayer")

    # Test adding cards
    card1 = SafeCard()
    card2 = DefuseCard()
    player.add_card(card1)
    player.add_card(card2)

    assert player.hand_size() == 2, "Should have 2 cards"
    assert player.has_card_type(DefuseCard), "Should have DefuseCard"

    # Test playing card
    played = player.play_card(0)
    assert played is not None, "Should play a card"
    assert player.hand_size() == 1, "Should have 1 card left"

    print("✅ Player operations test passed!")


def run_all_tests():
    """Run all tests."""
    print("="*60)
    print("🧪 Running Exploding Python Tests")
    print("="*60)

    try:
        test_deck_operations()
        test_player_operations()
        test_game_setup()

        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED!")
        print("="*60)
        return True
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        return False
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
