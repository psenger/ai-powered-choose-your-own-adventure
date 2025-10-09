"""
Deck class for managing the card collection in Exploding Python.
"""

import random
from typing import Optional
from card import Card


class Deck:
    """Manages the deck of cards with draw, shuffle, and insert operations."""

    def __init__(self, cards: Optional[list[Card]] = None):
        """
        Initialize a deck.

        Args:
            cards: Optional list of cards to start with
        """
        self.cards = cards if cards is not None else []

    def shuffle(self) -> None:
        """Randomly shuffle the deck."""
        random.shuffle(self.cards)

    def draw(self) -> Optional[Card]:
        """
        Draw a card from the top of the deck.

        Returns:
            The drawn card, or None if deck is empty
        """
        if self.is_empty():
            return None
        return self.cards.pop(0)

    def insert_at(self, position: int, card: Card) -> None:
        """
        Insert a card at a specific position in the deck.

        Args:
            position: Index to insert at (0 = top of deck)
            card: Card to insert
        """
        # Clamp position to valid range
        position = max(0, min(position, len(self.cards)))
        self.cards.insert(position, card)

    def peek(self, count: int = 3) -> list[Card]:
        """
        Look at the top N cards without removing them.

        Args:
            count: Number of cards to peek at

        Returns:
            List of top cards (may be shorter if deck has fewer cards)
        """
        return self.cards[:min(count, len(self.cards))]

    def size(self) -> int:
        """Get the number of cards in the deck."""
        return len(self.cards)

    def is_empty(self) -> bool:
        """Check if the deck is empty."""
        return len(self.cards) == 0

    def __str__(self) -> str:
        """String representation of the deck."""
        if self.is_empty():
            return "Deck: Empty"
        return f"Deck: {self.size()} cards remaining"

    def __repr__(self) -> str:
        """Detailed representation."""
        return f"Deck(cards={len(self.cards)})"
