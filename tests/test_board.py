from tic_tac_toe import Board, Player


def test_x_row_win():
    board = Board()

    board.board = [
        ["X", "X", "X"],
        ["-", "-", "-"],
        ["-", "-", "-"],
    ]

    assert board.check_winner() == Player.X


def test_o_column_win():
    board = Board()

    board.board = [
        ["O", "-", "-"],
        ["O", "-", "-"],
        ["O", "-", "-"],
    ]

    assert board.check_winner() == Player.O


def test_diagonal_win():
    board = Board()

    board.board = [
        ["X", "-", "-"],
        ["-", "X", "-"],
        ["-", "-", "X"],
    ]

    assert board.check_winner() == Player.X


def test_draw_no_winner():
    board = Board()

    board.board = [
        ["X", "O", "X"],
        ["X", "O", "O"],
        ["O", "X", "X"],
    ]

    assert board.check_winner() is None


def test_legal_moves():
    board = Board()

    board.board = [
        ["X", "O", "X"],
        ["-", "O", "-"],
        ["-", "-", "X"],
    ]

    assert board.get_legal_moves() == [
        (1, 0),
        (1, 2),
        (2, 0),
        (2, 1),
    ]


def test_apply_and_undo():
    board = Board()

    board.apply_move(Player.X, (0, 0))
    assert board.board[0][0] == "X"

    board.undo_move((0, 0))
    assert board.board[0][0] == "-"
