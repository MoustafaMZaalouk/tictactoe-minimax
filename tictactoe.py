"""Console Tic-Tac-Toe against a minimax computer player.

Board positions are numbered 1-9, left to right, top to bottom.
"""
WIN_LINES = [(1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7), (2, 5, 8), (3, 6, 9), (1, 5, 9), (3, 5, 7)]


def new_board():
    return {i: " " for i in range(1, 10)}


def print_board(board):
    rows = [f"{board[a]}|{board[b]}|{board[c]}" for a, b, c in ((1, 2, 3), (4, 5, 6), (7, 8, 9))]
    print("\n-+-+-\n".join(rows) + "\n")


def has_won(board, mark):
    return any(all(board[p] == mark for p in line) for line in WIN_LINES)


def is_draw(board):
    return all(v != " " for v in board.values())


def other(mark):
    return "O" if mark == "X" else "X"


def minimax(board, computer, maximizing):
    """Score from the computer's point of view: +1 win, 0 draw, -1 loss."""
    player = other(computer)
    if has_won(board, computer):
        return 1
    if has_won(board, player):
        return -1
    if is_draw(board):
        return 0
    mark = computer if maximizing else player
    scores = []
    for pos in board:
        if board[pos] == " ":
            board[pos] = mark
            scores.append(minimax(board, computer, not maximizing))
            board[pos] = " "
    return max(scores) if maximizing else min(scores)


def best_move(board, computer):
    best_score, move = -2, None
    for pos in board:
        if board[pos] == " ":
            board[pos] = computer
            score = minimax(board, computer, False)
            board[pos] = " "
            if score > best_score:
                best_score, move = score, pos
    return move


def play():
    board = new_board()
    player = ""
    while player not in ("X", "O"):
        player = input("What do you want to choose, X or O: ").strip().upper()
    computer = other(player)
    turn = "X"  # X always starts
    while True:
        print_board(board)
        if turn == player:
            try:
                pos = int(input(f"Enter a position for '{player}' (1-9): "))
            except ValueError:
                print("Please enter a number from 1 to 9.")
                continue
            if pos not in board or board[pos] != " ":
                print("Invalid position.")
                continue
        else:
            pos = best_move(board, computer)
            print(f"Bot plays {pos}")
        board[pos] = turn
        if has_won(board, turn):
            print_board(board)
            print("Player wins!" if turn == player else "Bot wins!")
            return
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            return
        turn = other(turn)


if __name__ == "__main__":
    play()
