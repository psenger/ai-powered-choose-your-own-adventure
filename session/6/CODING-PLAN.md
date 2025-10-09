# 🐍💥 Exploding Python - Coding Phase Plan (BMAD/PAC)

## 📋 Overview

This document outlines the **Big Design Up Front** and **Plan-And-Code** strategy for implementing the *Exploding Python* card game. We'll build this bottom-up, starting with foundational classes and working toward the complete game loop.

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────┐
│           Game (Orchestrator)           │
│  - Manages players, deck, turn order    │
│  - Game loop & win condition checking   │
└──────────┬──────────────────────────────┘
           │
           ├──────────┬──────────────┐
           │          │              │
    ┌──────▼─────┐ ┌──▼───────┐ ┌───▼────┐
    │   Player   │ │  Player  │ │  Deck  │
    │  - hand    │ │  - hand  │ │ - cards│
    │  - alive   │ │  - alive │ │        │
    └─────┬──────┘ └──────────┘ └────┬───┘
          │                           │
          │         ┌─────────────────┘
          │         │
       ┌──▼─────────▼──┐
       │     Card      │
       │ - name        │
       │ - description │
       │ - effect()    │
       └───────────────┘
```

---

## 📦 Phase 1: Core Classes (Bottom-Up)

### 1.1 Card Class (Base)

**File:** `card.py`

**Purpose:** Represent individual cards with polymorphic behavior.

**Structure:**
```python
class Card:
    def __init__(self, name: str, emoji: str, description: str)
    def effect(self, game, player) -> dict
    def __str__() -> str
    def __repr__() -> str
```

**Derived Classes:**
- `ExplodingPythonCard` - Triggers explosion
- `DefuseCard` - Cancels explosion
- `ShuffleCard` - Reshuffles deck
- `SkipCard` - Ends turn without draw
- `PeekCard` - Shows top 3 cards
- `SafeCard` - No effect (padding)

**Implementation Order:**
1. ✅ Base `Card` class with abstract `effect()`
2. ✅ `SafeCard` (simplest - no logic)
3. ✅ `SkipCard` (simple flag return)
4. ✅ `ShuffleCard` (interacts with deck)
5. ✅ `PeekCard` (read-only deck interaction)
6. ✅ `DefuseCard` (complex - requires user input)
7. ✅ `ExplodingPythonCard` (triggers game state change)

**Testing Checkpoint:**
- Can create each card type
- `__str__()` displays correctly with emoji
- Effect returns expected dict structure

---

### 1.2 Deck Class

**File:** `deck.py`

**Purpose:** Manage card collection with draw/shuffle/insert operations.

**Structure:**
```python
class Deck:
    def __init__(self, cards: list[Card] = None)
    def shuffle(self) -> None
    def draw(self) -> Card | None
    def insert_at(self, position: int, card: Card) -> None
    def peek(self, count: int = 3) -> list[Card]
    def size(self) -> int
    def is_empty(self) -> bool
    def __str__() -> str
```

**Key Behaviors:**
- `shuffle()` uses `random.shuffle()`
- `draw()` removes and returns top card (index 0)
- `insert_at()` allows placing card at specific position (0 = top)
- `peek()` returns cards without removing them
- Proper bounds checking for empty deck

**Testing Checkpoint:**
- Shuffle randomizes order
- Draw reduces deck size
- Insert places card at correct position
- Peek doesn't modify deck

---

### 1.3 Player Class

**File:** `player.py`

**Purpose:** Represent a player with hand management.

**Structure:**
```python
class Player:
    def __init__(self, name: str)
    def add_card(self, card: Card) -> None
    def remove_card(self, card: Card) -> bool
    def has_card_type(self, card_type: type) -> bool
    def get_cards_of_type(self, card_type: type) -> list[Card]
    def play_card(self, index: int) -> Card | None
    def show_hand(self) -> str
    def is_alive(self) -> bool
    def eliminate(self) -> None
    def hand_size(self) -> int
```

**Attributes:**
- `name: str`
- `hand: list[Card]`
- `alive: bool`

**Testing Checkpoint:**
- Can add/remove cards
- Hand displays correctly
- Card type checking works
- Elimination updates state

---

## 🎮 Phase 2: Game Orchestration

### 2.1 Game Class

**File:** `game.py`

**Purpose:** Orchestrate gameplay, turns, and win conditions.

**Structure:**
```python
class Game:
    def __init__(self, player_names: list[str])
    def setup(self) -> None
    def start(self) -> None
    def play_turn(self) -> bool
    def next_player(self) -> Player
    def check_winner(self) -> Player | None
    def handle_explosion(self, player: Player) -> bool
    def display_game_state(self) -> None
```

**Key Methods:**

#### `setup()`
1. Create deck with proper card distribution:
   - 4 Exploding Python cards (1 per player max)
   - 6 Defuse cards (1 per player + 2 extras)
   - 4 Shuffle cards
   - 4 Skip cards
   - 4 Peek cards
   - 18 Safe cards (padding)
2. Deal 1 Defuse to each player
3. Remove dealt Defuse cards from deck
4. Add Exploding Pythons to deck (num_players - 1)
5. Shuffle deck
6. Randomly select starting player

#### `play_turn()`
1. Display current player
2. Show player's hand
3. Offer to play a card (loop until skip/valid play)
4. Draw a card from deck
5. Apply card effect
6. Handle explosion if needed
7. Return `continue_game` flag

#### `handle_explosion()`
1. Check if player has Defuse
2. If yes:
   - Remove Defuse from hand
   - Prompt for position (0 to deck.size())
   - Insert Exploding Python back
3. If no:
   - Eliminate player
   - Display explosion message

#### `check_winner()`
- Count alive players
- Return winner if only 1 alive
- Return None if game continues

**Testing Checkpoint:**
- Setup creates valid deck
- Turn order cycles correctly
- Winner detection works
- Explosion handling with/without Defuse

---

## 🎨 Phase 3: User Interface (Console)

### 3.1 Display Functions

**File:** `ui.py` or integrated into classes

**Functions:**
```python
def clear_screen()
def print_banner(text: str)
def print_hand(player: Player)
def print_deck_info(deck: Deck)
def prompt_yes_no(question: str) -> bool
def prompt_choice(options: list[str]) -> int
def prompt_number(prompt: str, min_val: int, max_val: int) -> int
def animate_draw()
def show_explosion_message(player: Player)
def show_defuse_message(player: Player)
```

**Design Notes:**
- Use rich emoji output
- Clear, numbered menus
- Input validation with retry
- Dramatic pauses for suspense

---

## 🔄 Phase 4: Main Game Loop

### 4.1 Entry Point

**File:** `main.py`

**Structure:**
```python
def get_player_names() -> list[str]:
    """Prompt for 2-4 player names"""

def play_game():
    """Main game execution"""
    # 1. Get players
    # 2. Create game
    # 3. Setup
    # 4. Game loop until winner
    # 5. Display winner

def main():
    """Entry point with replay option"""
    while True:
        play_game()
        if not replay_prompt():
            break
```

---

## 📊 Phase 5: Testing Strategy

### Unit Tests
- `test_card.py` - Each card type's effect
- `test_deck.py` - Shuffle, draw, insert operations
- `test_player.py` - Hand management
- `test_game.py` - Game logic and win conditions

### Integration Tests
- Full game simulation with predetermined deck
- Edge cases:
  - Drawing last card
  - All but one player eliminated
  - Defuse placement at boundaries
  - Multiple consecutive explosions

### Manual Testing
- 2-player game
- 4-player game
- Player using Peek then Defuse strategically
- Empty deck scenario

---

## 📁 File Structure

```
card-game/
├── README.md                 # Game documentation
├── CODING-PLAN.md           # This file
├── main.py                  # Entry point
├── card.py                  # Card classes
├── deck.py                  # Deck class
├── player.py                # Player class
├── game.py                  # Game orchestrator
├── ui.py                    # Console UI helpers
├── requirements.txt         # Dependencies (if any)
└── tests/
    ├── test_card.py
    ├── test_deck.py
    ├── test_player.py
    └── test_game.py
```

---

## 🚀 Implementation Order (PAC)

### Sprint 1: Foundation (1-2 hours)
1. ✅ Create `card.py` with base `Card` class
2. ✅ Implement all card type subclasses
3. ✅ Create `deck.py` with `Deck` class
4. ✅ Test card creation and deck operations

### Sprint 2: Player & Basic Game (1 hour)
5. ✅ Create `player.py` with `Player` class
6. ✅ Create `game.py` with `Game` class skeleton
7. ✅ Implement `setup()` method
8. ✅ Test game initialization

### Sprint 3: Game Logic (2 hours)
9. ✅ Implement `play_turn()` method
10. ✅ Implement card effect handlers
11. ✅ Implement `handle_explosion()`
12. ✅ Implement `check_winner()`
13. ✅ Test game loop logic

### Sprint 4: UI & Polish (1 hour)
14. ✅ Create `ui.py` with display functions
15. ✅ Add emoji and formatting
16. ✅ Implement input prompts with validation
17. ✅ Add dramatic messages

### Sprint 5: Integration & Testing (1 hour)
18. ✅ Create `main.py`
19. ✅ End-to-end testing
20. ✅ Bug fixes and edge cases
21. ✅ Add replay functionality

---

## 🎯 Success Criteria

✅ **Functional Requirements:**
- 2-4 players can play a complete game
- All 6 card types work correctly
- Explosion/defuse mechanics function properly
- Game detects and announces winner
- Clear console interface with emoji

✅ **Code Quality:**
- Classes follow Single Responsibility Principle
- Methods are well-documented
- No magic numbers (use constants)
- Proper error handling for user input

✅ **User Experience:**
- Clear instructions at each step
- Input validation prevents crashes
- Visual feedback for all actions
- Fun and engaging messages

---

## 🔮 Extension Points (Post-MVP)

1. **AI Players** - Add computer opponents with strategies
2. **More Cards** - Attack, Reverse, Favor, Cat combos
3. **Persistence** - Save/load game state
4. **Statistics** - Track wins, explosion rates
5. **Network Play** - Multiplayer over sockets
6. **GUI Version** - PyGame or Tkinter interface

---

## 📝 Notes & Decisions

### Design Decisions:
- **Card effects return dicts** - Flexible for future expansion
- **Game holds all state** - Players/deck don't know about game
- **Index-based card selection** - Simple for console input
- **Bottom deck insertion** - Exploding Python goes to index 0-N

### Risk Mitigation:
- Deck could run out → Add check in game loop
- Invalid card plays → Validate before removing from hand
- Player input errors → Loop with validation
- Infinite game → Ensure at least 1 Python per remaining player

---

**Next Step:** Begin Sprint 1 - Create `card.py` with base and derived classes.
