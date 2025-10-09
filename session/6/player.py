"""
Player class for Exploding Python game.
"""

from typing import Optional
from card import Card


class Player:
    """Represents a player in the game."""

    def __init__(self, name: str):
        """
        Initialize a player.

        Args:
            name: The player's name
        """
        self.name = name
        self.hand: list[Card] = []
        self.alive = True

    def add_card(self, card: Card) -> None:
        """
        Add a card to the player's hand.

        Args:
            card: Card to add
        """
        self.hand.append(card)

    def remove_card(self, card: Card) -> bool:
        """
        Remove a specific card from the player's hand.

        Args:
            card: Card to remove

        Returns:
            True if card was removed, False if not found
        """
        if card in self.hand:
            self.hand.remove(card)
            return True
        return False

    def has_card_type(self, card_type: type) -> bool:
        """
        Check if player has a card of a specific type.

        Args:
            card_type: The class type to check for

        Returns:
            True if player has at least one card of that type
        """
        return any(isinstance(card, card_type) for card in self.hand)

    def get_cards_of_type(self, card_type: type) -> list[Card]:
        """
        Get all cards of a specific type from the player's hand.

        Args:
            card_type: The class type to filter by

        Returns:
            List of cards matching the type
        """
        return [card for card in self.hand if isinstance(card, card_type)]

    def play_card(self, index: int) -> Optional[Card]:
        """
        Play a card from hand by index.

        Args:
            index: Index of card in hand

        Returns:
            The played card, or None if index invalid
        """
        if 0 <= index < len(self.hand):
            return self.hand.pop(index)
        return None

    def show_hand(self) -> str:
        """
        Get a formatted string showing the player's hand.

        Returns:
            String representation of hand with indices
        """
        if not self.hand:
            return f"{self.name}'s hand: Empty"

        cards_str = "\n".join(
            [f"  [{i}] {card} - {card.description}"
             for i, card in enumerate(self.hand)]
        )
        return f"{self.name}'s hand:\n{cards_str}"

    def is_alive(self) -> bool:
        """Check if the player is still alive."""
        return self.alive

    def eliminate(self) -> None:
        """Eliminate the player from the game."""
        self.alive = False

    def hand_size(self) -> int:
        """Get the number of cards in hand."""
        return len(self.hand)

    def __str__(self) -> str:
        """String representation."""
        status = "Alive" if self.alive else "Eliminated"
        return f"{self.name} ({status}) - {self.hand_size()} cards"

    def __repr__(self) -> str:
        """Detailed representation."""
        return f"Player(name='{self.name}', alive={self.alive}, cards={self.hand_size()})"
