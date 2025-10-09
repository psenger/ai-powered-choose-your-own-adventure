# 🚀 Exploding Python - Quick Start Guide

## ✅ Installation

No dependencies required! Just Python 3.8+

## 🎮 How to Play

### Start the game:
```bash
python3 main.py
```

Or make it executable:
```bash
chmod +x main.py
./main.py
```

### Game Flow:

1. **Setup**: Enter 2-4 player names
2. **Each Turn**:
   - View your hand
   - Choose to play a card (optional) or draw
   - Draw a card from the deck
   - Survive or explode!
3. **Win**: Be the last player standing

## 🃏 Card Guide

| Card                      | What It Does                            | Strategy Tip                       |
|---------------------------|-----------------------------------------|------------------------------------|
| 🐍💥 **Exploding Python** | Eliminates you unless you have a Defuse | Avoid drawing this!                |
| 🧯 **Defuse**             | Save yourself from explosion            | Keep it until you need it          |
| 👀 **Peek**               | See top 3 cards                         | Use before drawing                 |
| 🔀 **Shuffle**            | Randomize the deck                      | Use when you know Python is on top |
| ⏭️ **Skip**               | End turn without drawing                | Skip when deck is dangerous        |
| 🪶 **Safe**               | Nothing happens                         | Just padding                       |

## 🧪 Testing

Run the test suite:
```bash
python3 test_game.py
```

## 📁 Project Structure

```
card-game/
├── main.py          # Entry point - run this!
├── game.py          # Game orchestrator
├── card.py          # Card classes
├── deck.py          # Deck management
├── player.py        # Player logic
├── ui.py            # Console UI helpers
├── test_game.py     # Test suite
├── README.md        # Full documentation
├── CODING-PLAN.md   # Development plan
└── QUICKSTART.md    # This file
```

## 💡 Pro Tips

1. **Peek before you draw** - Use Peek cards to see what's coming
2. **Save your Defuse** - Don't waste it early
3. **Shuffle strategically** - If Peek shows a Python on top, shuffle it away
4. **Skip when scared** - If you suspect danger, use Skip to end your turn
5. **Count the Pythons** - Track how many Exploding Pythons have been drawn

## 🎯 Example Session

```
python3 main.py

Would you like to see the rules? (y/n): n

How many players? (2-4): 2
Enter name for Player 1: Alice
Enter name for Player 2: Bob

🎲 Setting up the game...
Press Enter to begin...

[Game starts - players take turns]
[Alice plays Peek card, sees top 3 cards]
[Alice draws a Safe card - survives]
[Bob's turn - draws Exploding Python!]
[Bob uses Defuse, places Python at position 5]
[Game continues until one player remains]

🎉 Alice WINS! 🎉
```

## 🐛 Troubleshooting

**Problem**: "ImportError" or module not found
**Solution**: Make sure all Python files are in the same directory

**Problem**: Game crashes during play
**Solution**: Run `python3 test_game.py` to check for issues

**Problem**: Deck runs out of cards
**Solution**: This shouldn't happen! The game ensures enough Pythons remain.

## 🎨 Customization Ideas

Want to modify the game? Check out these files:

- **More cards**: Edit `card.py` to add new card types
- **Different deck composition**: Modify `game.py` setup() method
- **UI improvements**: Enhance `ui.py` with colors/animations
- **AI players**: Add computer opponents in `player.py`

## 📝 Development Notes

Created following the BMAD/PAC plan in `CODING-PLAN.md`.

All tests passing ✅
All 5 sprints completed ✅

---

**Ready to play?** Run `python3 main.py` and may the odds be ever in your favor! 🐍💥
