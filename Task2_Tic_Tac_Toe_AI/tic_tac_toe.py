"""
CodeOrbit Tech AI Internship - Task 2: Tic-Tac-Toe with Simple AI
A playable 3x3 console Tic-Tac-Toe game where the human (X) plays against
an unbeatable computer opponent (O) powered by the Minimax algorithm.
"""

HUMAN = "X"
AI = "O"
EMPTY = " "

# All 8 possible winning combinations (rows, columns, diagonals)
WIN_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6),             # Diagonals
]


def create_board():
    """Create and return an empty 3x3 board represented as a 9-element list."""
    return [EMPTY] * 9


def display_board(board):
    """Display the current 3x3 board, showing position numbers for empty cells."""
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            index = row * 3 + col
            # Show X/O if occupied, otherwise show the 1-9 position number
            cell_value = board[index] if board[index] != EMPTY else str(index + 1)
            cells.append(f" {cell_value} ")
        print("|".join(cells))
        if row < 2:
            print("---+---+---")
    print()


def check_winner(board):
    """Return 'X' or 'O' if a player has won, otherwise return None."""
    for a, b, c in WIN_COMBINATIONS:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_board_full(board):
    """Return True if there are no empty spaces left on the board."""
    return EMPTY not in board


def get_available_moves(board):
    """Return a list of indices (0-8) that are currently empty."""
    return [index for index, cell in enumerate(board) if cell == EMPTY]


def minimax(board, depth, is_maximizing):
    """
    Evaluate board positions recursively using the Minimax algorithm.

    Returns:
        int: +10 - depth if AI ('O') wins,
             depth - 10 if Human ('X') wins,
             0 for a draw.
    """
    winner = check_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        # AI's turn: maximize the score
        best_score = float("-inf")
        for move in get_available_moves(board):
            board[move] = AI
            score = minimax(board, depth + 1, False)
            board[move] = EMPTY
            best_score = max(best_score, score)
        return best_score
    else:
        # Human's turn: minimize the score
        best_score = float("inf")
        for move in get_available_moves(board):
            board[move] = HUMAN
            score = minimax(board, depth + 1, True)
            board[move] = EMPTY
            best_score = min(best_score, score)
        return best_score


def get_best_ai_move(board):
    """Find and return the optimal board index (0-8) for the AI player."""
    best_score = float("-inf")
    best_move = None

    for move in get_available_moves(board):
        board[move] = AI
        score = minimax(board, 0, False)
        board[move] = EMPTY
        if score > best_score:
            best_score = score
            best_move = move

    return best_move


def get_human_move(board):
    """Prompt the human player for a valid position (1-9) and return index (0-8)."""
    while True:
        user_input = input("Enter your move (1-9): ").strip()

        # Check that the input is an integer
        if not user_input.isdigit():
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        position = int(user_input)

        # Check that the number is within 1-9
        if position < 1 or position > 9:
            print("Out of range. Please choose a position from 1 to 9.")
            continue

        index = position - 1

        # Check that the chosen cell is not already occupied
        if board[index] != EMPTY:
            print(f"Position {position} is already occupied. Choose another spot.")
            continue

        return index


def play_game():
    """Run a single game of Tic-Tac-Toe between the human (X) and AI (O)."""
    board = create_board()

    print("=" * 40)
    print("  Tic-Tac-Toe with Minimax AI")
    print(f"  You are {HUMAN} | Computer is {AI}")
    print("=" * 40)
    display_board(board)

    while True:
        # Human turn (X)
        human_index = get_human_move(board)
        board[human_index] = HUMAN
        print(f"\nYou placed {HUMAN} at position {human_index + 1}:")
        display_board(board)

        if check_winner(board) == HUMAN:
            print("Congratulations! You won!")
            break
        if is_board_full(board):
            print("It's a draw! Well played.")
            break

        # Computer turn (O)
        print("Computer (O) is thinking...")
        ai_index = get_best_ai_move(board)
        board[ai_index] = AI
        print(f"Computer placed {AI} at position {ai_index + 1}:")
        display_board(board)

        if check_winner(board) == AI:
            print("Computer (O) wins! Better luck next time.")
            break
        if is_board_full(board):
            print("It's a draw! Well played.")
            break


def main():
    """Main entry point allowing the player to play multiple rounds."""
    try:
        while True:
            play_game()
            again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if again not in ("y", "yes"):
                print("Thanks for playing! Goodbye.")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited. Goodbye!")


if __name__ == "__main__":
    main()
