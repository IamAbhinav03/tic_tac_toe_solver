from tic_tac_toe import Board, Player


def test_find_best_move_speed(benchmark):
    board = Board()

    benchmark(board.find_best_move, Player.X)
