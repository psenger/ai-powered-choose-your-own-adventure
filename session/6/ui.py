"""
User interface helper functions for Exploding Python.
"""

import os
import time


def clear_screen() -> None:
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner(text: str) -> None:
    """
    Print a fancy banner with the given text.

    Args:
        text: Text to display in banner
    """
    width = max(60, len(text) + 4)
    print("\n" + "=" * width)
    print(text.center(width))
    print("=" * width + "\n")


def prompt_yes_no(question: str) -> bool:
    """
    Prompt user with a yes/no question.

    Args:
        question: Question to ask

    Returns:
        True for yes, False for no
    """
    while True:
        response = input(f"{question} (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'")


def prompt_choice(prompt: str, options: list[str]) -> int:
    """
    Display numbered options and get user's choice.

    Args:
        prompt: Prompt text
        options: List of option strings

    Returns:
        Index of selected option (0-based)
    """
    print(f"\n{prompt}")
    for i, option in enumerate(options):
        print(f"  [{i}] {option}")

    while True:
        try:
            choice = int(input(f"Choose (0-{len(options)-1}): "))
            if 0 <= choice < len(options):
                return choice
            print(f"Please enter a number between 0 and {len(options)-1}")
        except ValueError:
            print("Please enter a valid number")


def prompt_number(prompt: str, min_val: int, max_val: int) -> int:
    """
    Prompt for a number within a range.

    Args:
        prompt: Prompt text
        min_val: Minimum value
        max_val: Maximum value

    Returns:
        User's number choice
    """
    while True:
        try:
            value = int(input(f"{prompt} ({min_val}-{max_val}): "))
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a number between {min_val} and {max_val}")
        except ValueError:
            print("Please enter a valid number")


def animate_draw(pause: float = 0.5) -> None:
    """
    Create a brief animation for drawing a card.

    Args:
        pause: Time to pause in seconds
    """
    print("Drawing", end="", flush=True)
    for _ in range(3):
        time.sleep(pause / 3)
        print(".", end="", flush=True)
    print("\n")


def show_explosion_message(player_name: str) -> None:
    """
    Display dramatic explosion message.

    Args:
        player_name: Name of player who exploded
    """
    print("\n" + "💥" * 30)
    print(f"{'💀 BOOM! 💀'.center(60)}")
    print(f"{player_name} has been eliminated!")
    print("💥" * 30 + "\n")


def show_defuse_message(player_name: str) -> None:
    """
    Display dramatic defuse success message.

    Args:
        player_name: Name of player who defused
    """
    print("\n" + "🧯" * 30)
    print(f"{'✅ DEFUSED! ✅'.center(60)}")
    print(f"{player_name} survives!")
    print("🧯" * 30 + "\n")


def show_game_title() -> None:
    """Display the game title screen."""
    clear_screen()
    print("\n" + "="*60)
    print("🐍💥" + " EXPLODING PYTHON ".center(52) + "💥🐍")
    print("="*60)
    print("\nA deadly game of luck, strategy, and explosive reptiles!")
    print("\n" + "="*60 + "\n")


def show_rules() -> None:
    """Display the game rules."""
    print("""
🎯 OBJECTIVE:
   Be the last player standing without drawing an Exploding Python!

🃏 CARD TYPES:
   🐍💥 Exploding Python - Instant elimination (unless you have a Defuse)
   🧯 Defuse - Cancel an explosion and place the Python back
   🔀 Shuffle - Randomize the deck
   ⏭️  Skip - End your turn without drawing
   👀 Peek - See the top 3 cards
   🪶 Safe - Just a normal card

🎮 HOW TO PLAY:
   1. On your turn, you may play a card from your hand
   2. Then you MUST draw a card from the deck
   3. If you draw an Exploding Python without a Defuse, you're out!
   4. Last player alive wins!

Good luck! 🍀
    """)
    input("Press Enter to continue...")
