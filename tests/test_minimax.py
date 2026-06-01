from tic_tac_toe import Board, Player


def test_x_finds_immediate_win():
    board = Board()

    board.board = [
        ["X", "X", "-"],
        ["O", "O", "-"],
        ["-", "-", "-"],
    ]

    assert board.find_best_move(Player.X) == (0, 2)
