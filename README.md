# Chess with an AI opponent

A chess game in Python and Pygame, with a minimax opponent.

## What works

- Move validation for each piece's normal moves, plus check detection.
- Checkmate and stalemate detection. Castling, en passant and promotion are not
  implemented.
- A minimax opponent with alpha-beta pruning, at four difficulty levels: depth 2,
  3, 4 and 5.
- Move history.
- Click a piece to see its legal moves, click a highlighted square to move, click
  the same piece or an empty square to deselect.

## Requirements

Python 3.8 or newer and Pygame.

```bash
pip install pygame
```

## Running it

```bash
python chess_game.py
```

## Chess piece images

The game falls back to Unicode symbols, so images are optional. To download them:

```bash
python get_pieces.py
```

If that fetches SVG files, convert them to PNG and drop them in `pieces/`.

## Controls

- Left click: select a piece, make a move, or deselect.
- Close the window to quit.

## Files

- `chess_game.py`: the board, the rules, the AI and the interface.
- `get_pieces.py`: downloads piece images.
- `pieces/`: where they are stored, created on first run.

## Not built yet

Undo, save and load, sound, and animations.
