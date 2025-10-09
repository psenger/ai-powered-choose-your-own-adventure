"""
Card classes for Exploding Python game.

Base Card class and all derived card types with their specific effects.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game import Game
    from player import Player


class Card:
    """Base class for all cards in the game."""

    def __init__(self, name: str, emoji: str, description: str):
        """
        Initialize a card.

        Args:
            name: The name of the card
            emoji: Emoji representation of the card
            description: What the card does
        """
        self.name = name
        self.emoji = emoji
        self.description = description

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """
        Apply the card's effect.

        Args:
            game: The game instance
            player: The player who played the card

        Returns:
            dict with keys:
                - 'success': bool
                - 'message': str
                - 'skip_draw': bool (if True, player doesn't draw)
        """
        raise NotImplementedError("Subclasses must implement effect()")

    def __str__(self) -> str:
        """String representation with emoji."""
        return f"{self.emoji} {self.name}"

    def __repr__(self) -> str:
        """Detailed representation."""
        return f"Card(name='{self.name}', emoji='{self.emoji}')"


class SafeCard(Card):
    """Safe card - does nothing, just padding."""

    def __init__(self):
        super().__init__(
            name="Safe",
            emoji="🪶",
            description="Does nothing — just survives the draw."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """Safe cards have no effect."""
        return {
            'success': True,
            'message': f"{player.name} played a Safe card. Nothing happens!",
            'skip_draw': False
        }


class SkipCard(Card):
    """Skip card - ends turn without drawing."""

    def __init__(self):
        super().__init__(
            name="Skip",
            emoji="⏭️",
            description="End your turn without drawing a card."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """Skip the draw phase."""
        return {
            'success': True,
            'message': f"{player.name} played Skip! Turn ends without drawing.",
            'skip_draw': True
        }


class ShuffleCard(Card):
    """Shuffle card - shuffles the deck."""

    def __init__(self):
        super().__init__(
            name="Shuffle",
            emoji="🔀",
            description="Shuffle the deck randomly."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """Shuffle the deck."""
        game.deck.shuffle()
        return {
            'success': True,
            'message': f"{player.name} shuffled the deck! 🔀",
            'skip_draw': False
        }


class PeekCard(Card):
    """Peek card - look at top 3 cards."""

    def __init__(self):
        super().__init__(
            name="Peek",
            emoji="👀",
            description="Look at the top 3 cards of the deck."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """Show top 3 cards to the player."""
        top_cards = game.deck.peek(3)

        if not top_cards:
            message = f"{player.name} used Peek, but the deck is empty!"
        else:
            cards_str = ", ".join([str(card) for card in top_cards])
            message = f"{player.name} peeks at the top cards: {cards_str}"

        return {
            'success': True,
            'message': message,
            'skip_draw': False
        }


class DefuseCard(Card):
    """Defuse card - cancels an explosion."""

    def __init__(self):
        super().__init__(
            name="Defuse",
            emoji="🧯",
            description="Cancels an explosion; place the Exploding Python back anywhere in the deck."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """
        Defuse is typically not played directly - it's used reactively.
        But it can be played to discard it if needed.
        """
        return {
            'success': True,
            'message': f"{player.name} discarded a Defuse card.",
            'skip_draw': False
        }


class ExplodingPythonCard(Card):
    """Exploding Python - causes explosion unless defused."""

    def __init__(self):
        super().__init__(
            name="Exploding Python",
            emoji="🐍💥",
            description="If drawn, you explode and lose — unless you have a Defuse card."
        )

    def effect(self, game: 'Game', player: 'Player') -> dict:
        """
        Trigger explosion - this is handled by the game's handle_explosion method.
        This method shouldn't typically be called as a play action.
        """
        return {
            'success': False,
            'message': f"{player.name} drew an Exploding Python! 🐍💥",
            'skip_draw': True,
            'explosion': True
        }
