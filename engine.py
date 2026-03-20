from board import Board
from moves import ROOK_DIRS, BISHOP_DIRS, KNIGHT_DIRS

class ChessEngine:
    def __init__(self):
        self.board = Board()
        self.turn = 'w'
        self.game_over = False

    def make_move(self, start, end):
        piece = self.board.grid[start[0]][start[1]]
        if not piece or piece[0] != self.turn:
            return False, "Not your turn! Or maybe this case is empty🥲"
        if self.board.move_piece(start, end):
            self.turn = 'b' if self.turn == 'w' else 'w'
            return True
        return False, "Illegal move!"
    
    def check_ray(self, king_pos, enemy_color, threat_types, directions, max_steps=8):
        row, col = king_pos
        for dr, dc in directions:
            for i in range(1, max_steps + 1):
                nr, nc = row + dr * i, col + dc * i
                if not self.board.is_on_board(nr, nc):
                    break
                target = self.board.grid[nr][nc]
                if target is not None:
                    if target[0] == enemy_color and target[1] in threat_types:
                        return True
                    else:
                        break
        return False
    
    def check_pawn_threat(self, king_pos, color):
        row, col = king_pos
        direction = -1 if color == 'w' else 1
        enemy_paw = ('b' if color == 'w' else 'w') + 'P'
        for dc in [-1, 1]:
            nr, nc = row + direction, col + dc
            if self.board.is_on_board(nr, nc):
                if self.board.grid[nr][nc] == enemy_paw:
                    return True
        return False
    
    def is_in_check(self, color):
        king_pos = self.find_king(color)
        enemy_color = 'b' if color == 'w' else 'w'
        if self.check_ray(king_pos, enemy_color, ['R', 'Q'], ROOK_DIRS):
            return True
        if self.check_ray(king_pos, enemy_color, ['B', 'Q'], BISHOP_DIRS):
            return True
        if self.check_ray(king_pos, enemy_color, ['N'], KNIGHT_DIRS, max_steps=1):
            return True
        if self.check_pawn_threat(king_pos, color):
            return True