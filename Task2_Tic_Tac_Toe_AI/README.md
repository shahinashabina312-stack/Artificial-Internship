# Task 2: Tic-Tac-Toe with Simple AI

**CodeOrbit Tech AI Internship**

A console-based 3x3 Tic-Tac-Toe game written in pure Python where a human player (`X`) competes against an unbeatable computer opponent (`O`) powered by the **Minimax algorithm**. No external libraries or paid AI APIs are required.

---

## Features

- Playable 3x3 grid with clear position numbers (`1`–`9`) shown for available squares
- Human plays as `X`; computer plays as `O`
- Input validation for non-numeric inputs, out-of-range numbers, and already-occupied positions
- Unbeatable AI opponent using the Minimax search algorithm with depth-based scoring
- Automatic detection of wins, losses, and draws
- Option to play multiple rounds in a single session

---

## How the Minimax Algorithm Works

**Minimax** is a recursive decision-making algorithm used in two-player, zero-sum games (like Tic-Tac-Toe) where one player's gain is the other player's loss.

1. **Game Tree Exploration:** From the current board state, the AI simulates every legal move (`O`), then every possible human response (`X`), alternating turns until reaching terminal states (win, loss, or draw).
2. **Scoring Terminal States:**
   - **AI (`O`) wins:** `+10 - depth` (prefers winning in fewer moves)
   - **Human (`X`) wins:** `depth - 10` (prefers delaying a loss as long as possible)
   - **Draw:** `0`
3. **Maximizing & Minimizing:**
   - On the AI's turn (**maximizer**), it chooses the move with the **highest** score.
   - On the human's turn (**minimizer**), the algorithm assumes the human plays optimally and chooses the move with the **lowest** score.
4. **Optimal Decision:** By backing up scores from the terminal leaves to the root, the AI selects the move that guarantees at least a draw against optimal play and capitalizes immediately on any human mistake.

---

## Project Structure

```text
Task2_Tic_Tac_Toe_AI/
├── tic_tac_toe.py   # Main game logic and Minimax AI implementation
└── README.md        # Project documentation and sample gameplay
```

---

## How to Run

### Prerequisites

- Python 3.6 or higher (uses only the Python standard library)

### Steps

1. Open a terminal and navigate to the project folder:
   ```bash
   cd Task2_Tic_Tac_Toe_AI
   ```
2. Run the game:
   ```bash
   python tic_tac_toe.py
   ```
   *(On some Windows systems, use `py tic_tac_toe.py`.)*

---

## Sample Gameplay

```text
========================================
  Tic-Tac-Toe with Minimax AI
  You are X | Computer is O
========================================

 1 | 2 | 3 
---+---+---
 4 | 5 | 6 
---+---+---
 7 | 8 | 9 

Enter your move (1-9): 5

You placed X at position 5:

 1 | 2 | 3 
---+---+---
 4 | X | 6 
---+---+---
 7 | 8 | 9 

Computer (O) is thinking...
Computer placed O at position 1:

 O | 2 | 3 
---+---+---
 4 | X | 6 
---+---+---
 7 | 8 | 9 

Enter your move (1-9): 1
Position 1 is already occupied. Choose another spot.
Enter your move (1-9): abc
Invalid input. Please enter a number between 1 and 9.
Enter your move (1-9): 3

You placed X at position 3:

 O | 2 | X 
---+---+---
 4 | X | 6 
---+---+---
 7 | 8 | 9 

Computer (O) is thinking...
Computer placed O at position 7:

 O | 2 | X 
---+---+---
 4 | X | 6 
---+---+---
 O | 8 | 9 
```
*(Game continues until either player gets 3 in a row or the board fills up for a draw.)*
