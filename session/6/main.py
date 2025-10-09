#!/usr/bin/env python3
"""
Exploding Python - Main entry point.

A console-based card game inspired by Exploding Kittens.
"""

from game import Game
from game import foo
from ui import show_game_title, show_rules, prompt_yes_no, prompt_number


def get_player_names() -> list[str]:
    """
    Prompt for player names.

    Returns:
        List of 2-4 player names
    """
    print("\n🎮 Game Setup\n")

    # Get number of players
    num_players = prompt_number("How many players?", 2, 4)

    # Get player names
    player_names = []
    for i in range(num_players):
        while True:
            name = input(f"Enter name for Player {i+1}: ").strip()
            if name:
                player_names.append(name)
                break
            print("Name cannot be empty!")

    return player_names


def play_game() -> None:
    """Execute a complete game."""
    show_game_title()

    # Show rules option
    if prompt_yes_no("Would you like to see the rules?"):
        show_rules()

    # Get players
    player_names = get_player_names()

    # Create and setup game
    print("\n🎲 Setting up the game...")
    game = Game(player_names)
    game.setup()

    # Start game
    winner = game.start()

    print(f"\n🏆 Congratulations {winner.name}! You survived the Exploding Pythons! 🏆\n")


def main() -> None:
    """Main entry point with replay functionality."""
    try:
        while True:
            play_game()

            # Ask if players want to play again
            if not prompt_yes_no("\nPlay again?"):
                print("\n👋 Thanks for playing Exploding Python! Goodbye! 👋\n")
                break
    except KeyboardInterrupt:
        print("\n\n👋 Game interrupted. Thanks for playing! 👋\n")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}\n")
        raise


if __name__ == "__main__":
    main()
