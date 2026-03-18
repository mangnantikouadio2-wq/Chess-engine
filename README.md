# Python Chess Engine

A simple chess engine written in python.

## Features

- Chess board representation(8x8 grid)
- Move generation for all pieces
- Modular architecture (board + move logic)

## Project structure

chess_project/
├── board.py # board representation and move handeling
├── moves.py # move generation for each piece
└── README.md # read me!

## How it works

The board is represented as an 8x8 grid where each piece is encoded as:

- 'wP' → white pawn
- 'bQ' → black queen
- etc.

Move generation is handeled through a dictionary that maps piece type to their movement logic.

## Future improvements

- Check detection
- Checkmate detection
- Pawn promotion
- Graphic interface
- Moves history
- AI
