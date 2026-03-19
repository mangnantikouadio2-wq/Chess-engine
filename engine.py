from board import Board

class ChessEngine:
    def __init__(self):
        self.board = Board()
        self.turn = 'w'
        self.game_over = False

    def make_move(self, start, end):
        piece = self.board.grid[start[0]][start[1]]
        if not piece or piece[0] != self.turn:
            return False, "Not your turn! Or maybe this case is empty"
        if self.board.move_piece(start, end):
            self.turn = 'b' if self.turn == 'w' else 'w'
            return True
        return False, "Illegal move!"