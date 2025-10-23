import math

# --- Global Constants ---
HUMAN = 'X'
AI = 'O'
EMPTY = ' '

# --- Game Logic Functions ---

def print_board(board):
    """Prints the Tic-Tac-Toe board to the console."""
    print("-------")
    for i in range(3):
        row = f"|{board[i*3]}|{board[i*3 + 1]}|{board[i*3 + 2]}|"
        print(row)
        print("-------")

def check_winner(board):
    """
    Checks for a winning condition.
    Returns the winning player ('X' or 'O') or None.
    """
    win_conditions = [
        # Rows
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        # Columns
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        # Diagonals
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] and board[a] != EMPTY:
            return board[a]
    
    # Check for a tie (if no winner and no empty cells)
    if EMPTY not in board:
        return 'TIE'
        
    return None

def get_empty_indices(board):
    """Returns a list of indices where the board is empty."""
    return [i for i, spot in enumerate(board) if spot == EMPTY]

# --- Minimax Algorithm Implementation ---

def minimax(board, depth, is_maximizing):
    """
    The core recursive function for the Minimax algorithm.
    It determines the optimal value of the current game state.
    """
    # 1. Check for terminal state (Base Case)
    winner = check_winner(board)
    if winner:
        if winner == AI:
            # AI wins: return high score, adjusted by depth
            return 10 - depth
        elif winner == HUMAN:
            # Human wins: return low score, adjusted by depth
            return -10 + depth
        else: # 'TIE'
            return 0

    if is_maximizing:
        # AI (Maximizer): Tries to maximize the score
        best_score = -math.inf
        for move in get_empty_indices(board):
            board[move] = AI
            score = minimax(board, depth + 1, False)
            board[move] = EMPTY  # Backtrack: undo the move
            best_score = max(best_score, score)
        return best_score
    else:
        # Human (Minimizer): Tries to minimize the score
        best_score = math.inf
        for move in get_empty_indices(board):
            board[move] = HUMAN
            score = minimax(board, depth + 1, True)
            board[move] = EMPTY  # Backtrack: undo the move
            best_score = min(best_score, score)
        return best_score

def find_best_move(board):
    """
    Finds the optimal move index for the AI player.
    It iterates over all possible moves and selects the one
    that yields the highest Minimax score.
    """
    best_score = -math.inf
    best_move = -1

    for move in get_empty_indices(board):
        # 1. Try the move
        board[move] = AI
        
        # 2. Calculate the score for this move
        # The next turn will be the minimizing player (Human)
        score = minimax(board, 0, False)
        
        # 3. Undo the move (Backtrack)
        board[move] = EMPTY
        
        # 4. Update the best move if the current score is higher
        if score > best_score:
            best_score = score
            best_move = move

    return best_move

# --- Command Line Interface (CLI) ---

def main():
    """Main function to run the command-line game."""
    print("\n--- Unbeatable Tic-Tac-Toe (AI Internship Task) ---")
    print(f"You are '{HUMAN}', the AI is '{AI}'.")
    print("The board positions are 0-8 (left-to-right, top-to-bottom).")
    
    current_board = [EMPTY] * 9
    current_player = HUMAN # Start with the human player

    while True:
        print("\nCurrent Board:")
        print_board(current_board)
        
        winner = check_winner(current_board)
        if winner:
            if winner == 'TIE':
                print("Game Over! It's a Tie.")
            else:
                print(f"Game Over! {winner} Wins!")
            break

        if current_player == HUMAN:
            while True:
                try:
                    move = int(input(f"Your turn ({HUMAN}). Enter a move (0-8): "))
                    if 0 <= move <= 8 and current_board[move] == EMPTY:
                        current_board[move] = HUMAN
                        current_player = AI
                        break
                    else:
                        print("Invalid move. Please choose an empty cell between 0 and 8.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
        
        elif current_player == AI:
            print(f"AI's turn ({AI}). Thinking...")
            # AI always finds the optimal move
            ai_move = find_best_move(current_board)
            
            if ai_move != -1:
                current_board[ai_move] = AI
                print(f"AI chooses position {ai_move}")
                current_player = HUMAN
            else:
                # Should only happen if the board is full (tie)
                print("AI could not find a move. This shouldn't happen.")
                break


if __name__ == "__main__":
    main()
