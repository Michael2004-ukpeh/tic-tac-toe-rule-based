# Initialize board
board = [" " for _ in range(9)]

# Let the user choose their symbol
user_symbol = input("Do you want to be X or O? ").lower().strip()
ai_symbol = "o" if user_symbol == "x" else "x"

wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
]
# Helpers
def get_current_player(board):
    """Determine whose turn it is based on the board state."""
    x_count = board.count("x")
    o_count = board.count("o")
    return "x" if x_count == o_count else "o"


def is_winner(board, player):
    """Check if the given player has won."""
  
    return any(all(board[i] == player for i in combo) for combo in wins)


def is_board_full(board):
    """Check if the board is completely filled."""
    return " " not in board

def draw_board(board):
    """Draw the current state of the board."""
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

# AI Logic
def win(board, player):
    """Check if the player can win in the next move."""
    for i in range(9):
        if board[i] == " ":
            board[i] = player
            if is_winner(board, player):
                board[i] = " "
                return i
            board[i] = " "
    return None


def two_possible_wins(board, player):
    """Check if the player has two possible winning moves and returnn them."""
    winning_moves = []
    for i in range(9):
        if board[i] == " ":
            board[i] = player
            if is_winner(board, player):
                winning_moves.append(i)
            board[i] = " "
            if len(winning_moves) == 2:  # Stop once we find 2 winning moves\
                break
    return winning_moves


def play(board):
    """Rule-based AI move decision with winning tactics."""
    current_player = get_current_player(board)
    if current_player != ai_symbol:
        return None  # it's not AI's turn

    opponent = "o" if ai_symbol == "x" else "x"

    # 1. Can AI win now?
    winning_move = win(board, ai_symbol)
    if winning_move is not None:
        return winning_move

    # 2. Must block opponent's winning move?
    blocking_move = win(board, opponent)
    if blocking_move is not None:
        return blocking_move

    # 3. Create two possible wins)?
    ai_forks = two_possible_wins(board, ai_symbol)
    if len(ai_forks) >= 2:
        return ai_forks[0]  # Take any of the fork positions

    # 4. Block opponent's fork
    opponent_forks = two_possible_wins(board, opponent)
    if len(opponent_forks) >= 2:
        return opponent_forks[0]  # Block any of the fork positions

    # 5. Take center
    if board[4] == " ":
        return 4

    # 6. Take opposite corner if opponent has a corner
    corners = [0, 2, 6, 8]
    opposite_corners = {0: 8, 2: 6, 6: 2, 8: 0}
    for corner in corners:
        if board[corner] == opponent:
            opposite = opposite_corners[corner]
            if board[opposite] == " ":
                return opposite

    # 7. Take any empty corner
    for corner in corners:
        if board[corner] == " ":
            return corner

    # 8. Take any empty side
    for side in [1, 3, 5, 7]:
        if board[side] == " ":
            return side

    return None  # No valid move found


# --- Game Loop ---
print("Starting Tic-Tac-Toe!")
while not is_board_full(board):
    current_player = get_current_player(board)
    draw_board(board) 
    print(f"It's {current_player.upper()}'s turn.")

    if current_player == user_symbol:
        move = int(input("Enter your move (0–8): "))
        if board[move] != " ":
            print("Illegal move! You lose.")
            break
        board[move] = user_symbol
        draw_board(board)
    else:
        move = play(board)
        if move is None:
            print("No moves left.")
            break
        print(f"AI ({ai_symbol.upper()}) plays at {move}")
        board[move] = ai_symbol
        draw_board(board)

    if is_winner(board, current_player):
        draw_board(board)
        print(f"{current_player.upper()} wins!")
        break
else:
    print("\nFinal Board:", board)
    print("It's a draw!")