class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        self.setup_pieces()
    
    def setup_pieces(self):
        for i in range(8):
            self.grid[6][i] = 'wP'
        for i in range(8):
            self.grid[1][i] = 'bP'
        self.grid[7][0], self.grid[7][7] = 'wR', 'wR'
        self.grid[0][0], self.grid[0][7] = 'bR', 'bR'
        self.grid[7][1], self.grid[7][6] = 'wN', 'wN'
        self.grid[0][1], self.grid[0][6] = 'bN', 'bN'
        self.grid[7][2], self.grid[7][5] = 'wB', 'wB'
        self.grid[0][2], self.grid[0][5] = 'bB', 'bB'
        self.grid[7][3], self.grid[0][3] = 'wQ', 'bQ'
        self.grid[7][4], self.grid[0][4] = 'wK', 'bK'
    
    def __str__(self):
        res = ""
        for row in self.grid:
            line = ""
            for case in row:
                if case is None:
                    line += ". "
                else:
                    line += case + " "
            res += line + "\n"
        return res
    
    def move_piece(self, start_pos, end_pos):
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        piece = self.grid[start_row][start_col]
        if piece is None:
            print("Erreur: Pas de piece sur cette la case de départ!")
            return False
        self.grid[end_row][end_col] = piece
        self.grid[start_row][start_col] = None
        return True
    
if __name__ == "__main__":
    game_board = Board()
    print("plateau initial:")
    print(game_board)
    print("Déplacement du pion blanc de (6, 0) vers (4, 0)...")
    if game_board.move_piece((6, 0), (4, 0)):
        print(game_board)
    print("Déplacement du pion noir de (1, 1) vers (4, 0)")
    game_board.move_piece((1, 1), (4, 0))
    print(game_board)