ROOK_DIRS = [(1,0), (-1, 0), (0, 1), (0, -1)]
BISHOP_DIRS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
KNIGHT_DIRS = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
QUEEN_DIRS = ROOK_DIRS + BISHOP_DIRS
KING_DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

def get_slicing_moves(board, pos, directions):
    moves = []
    row, col = pos
    color = board.grid[row][col][0]
    for dr, dc in directions:
        for i in range(1, 8):
            nr, nc = row + dr * i, col + dc * i
            if not board.is_on_board(nr, nc):
                break
            target = board.grid[nr][nc]
            if target is None:
                moves.append((nr, nc))
            elif target[0] != color:
                moves.append((nr, nc))
                break
            else:
                break
    return moves

def get_stepping_moves(board, pos, directions):
    moves = []
    row, col = pos
    color = board.grid[row][col][0]
    for dr, dc in directions:
        r, c = row + dr, col + dc
        if not board.is_on_board(r, c):
            continue
        target = board.grid[r][c]
        if target is None:
            moves.append((r, c))
        elif target[0] != color:
            moves.append((r, c))
        else:
            continue
    return moves

def get_rook_moves(board, pos):
    return get_slicing_moves(board, pos, ROOK_DIRS)

def get_bishop_moves(board, pos):
    return get_slicing_moves(board, pos, BISHOP_DIRS)

def get_queen_moves(board, pos):
    return get_rook_moves(board, pos, QUEEN_DIRS)

def get_king_moves(board, pos): 
    return get_stepping_moves(board, pos, KING_DIRS)

def get_knight_moves(board, pos):
    return get_stepping_moves(board, pos, KNIGHT_DIRS)

def get_pawn_moves(board, pos):
    moves = []
    row, col = pos
    piece = board.grid[row][col]
    color = piece[0]
    direction = -1 if color == 'w' else 1
    start_row = 6 if color == 'w' else 1
    if board.is_on_board(row + direction, col):
        if board.grid[row + direction][col] is None:
            moves.append((row + direction, col))
            if row == start_row and board.grid[row + 2 * direction][col] is None:
                moves.append((row + 2 * direction, col))
    for dc in [-1, 1]:
        nr, nc = row + direction, col + dc
        if board.is_on_board(nr, nc):
            target = board.grid[nr][nc]
            if target is not None and target[0] != color:
                moves.append((nr, nc))
    return moves
