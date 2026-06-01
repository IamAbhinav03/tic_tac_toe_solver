import sys
from tic_tac_toe import Board, Player
import pytest


def current_recursion_depth() -> int:
    frame = sys._getframe()
    depth = 0
    while frame is not None:
        depth += 1
        frame = frame.f_back
    return depth


def test_recursion_limit_trigger():
    original_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(current_recursion_depth() + 5)
    board = Board()
    try:
        with pytest.raises(RecursionError):
            board.find_best_move(Player.X)
    finally:
        sys.setrecursionlimit(original_limit)
