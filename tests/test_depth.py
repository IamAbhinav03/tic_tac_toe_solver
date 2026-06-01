from tic_tac_toe import Board, Player

def test_full_minimax_from_empty():
    board = Board()
    # This should explore the full tree. If it doesn't error, then no infinite recursion.
    # We already saw benchmark pass, so it likely won't error.
    move = board.find_best_move(Player.X)
    assert move is not None

def test_minimax_recursion_depth():
    import sys
    print(f"Recursion limit: {sys.getrecursionlimit()}")
    board = Board()
    # Empty board should only go 9 levels deep.
    board.find_best_move(Player.X)
