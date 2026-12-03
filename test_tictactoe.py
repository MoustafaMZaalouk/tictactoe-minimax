"""Exhaustive check: the computer never loses, whatever the human plays, as X or as O."""
from tictactoe import new_board, has_won, is_draw, best_move, other

games = 0


def explore(board, turn, computer):
    """Human tries every legal move; computer answers with best_move."""
    global games
    if has_won(board, computer):
        games += 1
        return
    assert not has_won(board, other(computer)), f"computer lost: {board}"
    if is_draw(board):
        games += 1
        return
    if turn == computer:
        pos = best_move(board, computer)
        board[pos] = computer
        explore(board, other(turn), computer)
        board[pos] = " "
    else:
        for pos in [p for p in board if board[p] == " "]:
            board[pos] = turn
            explore(board, other(turn), computer)
            board[pos] = " "


def test_computer_never_loses():
    for computer in ("X", "O"):
        explore(new_board(), "X", computer)
    print(f"checked {games} complete games, computer never lost")


def test_takes_immediate_win_and_blocks():
    b = new_board(); b.update({1: "O", 2: "O"})
    assert best_move(b, "O") == 3          # win
    b = new_board(); b.update({1: "X", 2: "X", 5: "O"})
    assert best_move(b, "O") == 3          # block


if __name__ == "__main__":
    test_computer_never_loses(); test_takes_immediate_win_and_blocks(); print("OK")
