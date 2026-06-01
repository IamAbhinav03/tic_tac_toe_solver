import pprint
from enum import Enum


class Player(Enum):
    X = 1
    O = 0


class Board:
    def __init__(self) -> None:
        self.board: list[list] = [
            ["-", "-", "-"],
            ["-", "-", "-"],
            ["-", "-", "-"],
        ]

    def print_board(self) -> None:
        pprint.print(self.board)

    def check_winner(self) -> Player | None:
        win_state = [
            # rows
            [self.board[0][0], self.board[0][1], self.board[0][2]],
            [self.board[1][0], self.board[1][1], self.board[1][2]],
            [self.board[2][0], self.board[2][1], self.board[2][2]],
            # columns
            [self.board[0][0], self.board[1][0], self.board[2][0]],
            [self.board[0][1], self.board[1][1], self.board[2][1]],
            [self.board[0][2], self.board[1][2], self.board[2][2]],
            # diagonal
            [self.board[0][0], self.board[1][1], self.board[2][2]],
            [self.board[0][2], self.board[1][1], self.board[2][0]],
        ]

        for row in win_state:
            if row[0] == row[1] == row[2] == "X":
                return Player.X

            elif row[0] == row[1] == row[2] == "O":
                return Player.O

        return None

    def is_terminal(self) -> bool:
        winner = self.check_winner()
        if winner is not None:
            return True
        else:
            for row in self.board:
                if "-" in row:
                    return False

        return True  # draw

    def get_legal_moves(self) -> list[tuple[int, int]]:
        out: list = []
        for i in range(len(self.board)):
            for j in range(len(self.board[i])):
                if self.board[i][j] == "-":
                    out.append((i, j))
        return out

    def apply_move(self, player: Player, cell: tuple[int, int]) -> None:

        row, col = cell
        assert self.board[row][col] == "-"

        if player == Player.X:
            self.board[row][col] = "X"
        else:
            self.board[row][col] = "O"

    def undo_move(self, cell: tuple[int, int]) -> None:
        row, col = cell

        assert self.board[row][col] != "-"

        self.board[row][col] = "-"

    def minimax(self, current_player):
        if self.is_terminal():
            winner = self.check_winner()

            if winner == Player.X:
                return 1
            elif winner == Player.O:
                return -1
            else:
                return 0
        else:
            moves = self.get_legal_moves()
            if current_player == Player.X:
                best_score = float("-inf")
                for move in moves:
                    self.apply_move(current_player, move)
                    score = self.minimax(Player.O)
                    if score > best_score:
                        best_score = score
                    self.undo_move(move)
                return best_score
            else:
                best_score = float("inf")
                for move in moves:
                    self.apply_move(current_player, move)
                    score = self.minimax(Player.X)
                    if score < best_score:
                        best_score = score
                    self.undo_move(move)
                return best_score

    def find_best_move(self, player: Player):
        best_move = None

        if player == Player.X:
            best_score = float("-inf")
            for move in self.get_legal_moves():
                self.apply_move(player, move)
                score = self.minimax(Player.O)
                self.undo_move(move)

                if score > best_score:
                    best_score = score
                    best_move = move

        else:
            best_score = float("inf")
            for move in self.get_legal_moves():
                self.apply_move(player, move)
                score = self.minimax(Player.X)
                self.undo_move(move)

                if score < best_score:
                    best_score = score
                    best_move = move

        return best_move


def main():
    print("Hello from tic-tac-toe-solver!")


if __name__ == "__main__":
    main()
