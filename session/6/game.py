"""
Game orchestrator for Exploding Python.
"""

import random
from typing import Optional
from deck import Deck
from player import Player
from card import (
    Card, SafeCard, SkipCard, ShuffleCard, PeekCard,
    DefuseCard, ExplodingPythonCard
)


class Game:
    """Main game orchestrator managing players, deck, and game flow."""

    def __init__(self, player_names: list[str]):
        """
        Initialize a new game.

        Args:
            player_names: List of 2-4 player names
        """
        if not (2 <= len(player_names) <= 4):
            raise ValueError("Game requires 2-4 players")

        self.players = [Player(name) for name in player_names]
        self.deck = Deck()
        self.turn_index = 0
        self.game_over = False

    def setup(self) -> None:
        """
        Set up the game:
        1. Build deck with proper card distribution
        2. Deal 1 Defuse to each player
        3. Add Exploding Pythons (num_players - 1)
        4. Shuffle deck
        5. Randomly select starting player
        """
        num_players = len(self.players)

        # Build the deck
        deck_cards = []

        # Add Defuse cards (1 per player + 2 extras = 6 total for max players)
        defuse_cards = [DefuseCard() for _ in range(num_players + 2)]

        # Deal 1 Defuse to each player
        for player in self.players:
            player.add_card(defuse_cards.pop(0))

        # Add remaining Defuse cards to deck
        deck_cards.extend(defuse_cards)

        # Add other cards
        deck_cards.extend([ShuffleCard() for _ in range(4)])
        deck_cards.extend([SkipCard() for _ in range(4)])
        deck_cards.extend([PeekCard() for _ in range(4)])
        deck_cards.extend([SafeCard() for _ in range(18)])

        # Create deck and shuffle
        self.deck = Deck(deck_cards)
        self.deck.shuffle()

        # Add Exploding Python cards (num_players - 1)
        for _ in range(num_players - 1):
            self.deck.cards.append(ExplodingPythonCard())

        # Shuffle again to mix in the Pythons
        self.deck.shuffle()

        # Random starting player
        self.turn_index = random.randint(0, num_players - 1)

    def current_player(self) -> Player:
        """Get the current player."""
        return self.players[self.turn_index]

    def next_player(self) -> None:
        """Move to the next alive player."""
        original_index = self.turn_index
        while True:
            self.turn_index = (self.turn_index + 1) % len(self.players)
            if self.players[self.turn_index].is_alive():
                break
            # Safety check to prevent infinite loop
            if self.turn_index == original_index:
                break

    def alive_players(self) -> list[Player]:
        """Get list of players still alive."""
        return [p for p in self.players if p.is_alive()]

    def check_winner(self) -> Optional[Player]:
        """
        Check if there's a winner.

        Returns:
            The winning player if only 1 alive, None otherwise
        """
        alive = self.alive_players()
        if len(alive) == 1:
            return alive[0]
        return None

    def handle_explosion(self, player: Player, exploding_card: Card) -> bool:
        """
        Handle an explosion.

        Args:
            player: Player who drew the Exploding Python
            exploding_card: The Exploding Python card

        Returns:
            True if player survived (used Defuse), False if eliminated
        """
        print(f"\n💥 {player.name} drew an Exploding Python! 🐍💥\n")

        # Check if player has a Defuse card
        if player.has_card_type(DefuseCard):
            print(f"🧯 {player.name} has a Defuse card!")
            defuse_cards = player.get_cards_of_type(DefuseCard)

            # Use the first Defuse card
            defuse = defuse_cards[0]
            player.remove_card(defuse)
            print(f"🧯 {player.name} used {defuse} to defuse the explosion!")

            # Ask where to place the Exploding Python back
            deck_size = self.deck.size()
            print(f"\nChoose where to place the Exploding Python back in the deck:")
            print(f"  (0 = top, {deck_size} = bottom)")

            while True:
                try:
                    position = int(input(f"Position (0-{deck_size}): "))
                    if 0 <= position <= deck_size:
                        break
                    print(f"Please enter a number between 0 and {deck_size}")
                except ValueError:
                    print("Please enter a valid number")

            self.deck.insert_at(position, exploding_card)
            print(f"🐍 Exploding Python placed at position {position}")
            return True
        else:
            # No Defuse - player is eliminated
            print(f"☠️  {player.name} has no Defuse card and is eliminated!")
            player.eliminate()
            return False

    def play_turn(self) -> bool:
        """
        Execute one player's turn.

        Returns:
            True if game should continue, False if game over
        """
        player = self.current_player()

        print(f"\n{'='*60}")
        print(f"🎮 {player.name}'s Turn")
        print(f"{'='*60}")
        print(f"Deck: {self.deck.size()} cards remaining\n")

        # Show player's hand
        print(player.show_hand())

        # Ask if player wants to play a card
        skip_draw = False

        if player.hand_size() > 0:
            print(f"\nOptions:")
            print(f"  [P] Play a card")
            print(f"  [D] Draw from deck")

            choice = input("Your choice: ").strip().upper()

            if choice == 'P':
                # Play a card
                while True:
                    try:
                        card_index = int(input(f"Enter card index (0-{player.hand_size()-1}), or -1 to cancel: "))
                        if card_index == -1:
                            break
                        if 0 <= card_index < player.hand_size():
                            card = player.play_card(card_index)
                            if card:
                                print(f"\n🎴 {player.name} plays {card}")
                                result = card.effect(self, player)
                                print(result['message'])
                                skip_draw = result.get('skip_draw', False)
                                break
                        else:
                            print(f"Please enter 0-{player.hand_size()-1} or -1")
                    except ValueError:
                        print("Please enter a valid number")

        # Draw phase (unless skipped)
        if not skip_draw:
            if self.deck.is_empty():
                print(f"\n⚠️  Deck is empty! {player.name} survives without drawing.")
            else:
                print(f"\n🎯 {player.name} draws a card...")
                input("Press Enter to draw...")

                drawn_card = self.deck.draw()
                print(f"\n🃏 Drew: {drawn_card}\n")

                # Check if it's an Exploding Python
                if isinstance(drawn_card, ExplodingPythonCard):
                    survived = self.handle_explosion(player, drawn_card)
                    if not survived:
                        # Check for winner
                        winner = self.check_winner()
                        if winner:
                            self.game_over = True
                            return False
                else:
                    # Add card to hand
                    player.add_card(drawn_card)
                    print(f"✅ {player.name} safely adds {drawn_card} to their hand")

        # Move to next player
        input("\nPress Enter to continue...")
        self.next_player()

        return True

    def start(self) -> Player:
        """
        Start and run the game loop.

        Returns:
            The winning player
        """
        print("\n" + "="*60)
        print("🐍💥 Welcome to EXPLODING PYTHON! 💥🐍")
        print("="*60)
        print(f"\nPlayers: {', '.join(p.name for p in self.players)}")
        print(f"Starting player: {self.current_player().name}\n")
        input("Press Enter to begin...")

        # Game loop
        while not self.game_over:
            if not self.play_turn():
                break

            # Check for winner after each turn
            winner = self.check_winner()
            if winner:
                self.game_over = True
                break

        # Announce winner
        winner = self.check_winner()
        print("\n" + "="*60)
        print(f"🎉 {winner.name} WINS! 🎉")
        print("="*60)

        return winner
