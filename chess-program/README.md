# Chess Game with AI Opponent

A fully-functional chess game built with Python and Pygame, featuring an AI opponent using the Minimax algorithm.

## Features

- Complete chess rule engine with all piece movements
- AI opponent with intelligent move selection
- Move validation and check detection
- Move history tracking
- Clean, intuitive user interface with proper chess piece icons
- Piece selection with backtracking (click same piece or empty space to deselect)
- Real-time game state updates

## Requirements

- Python 3.8 or higher
- Pygame library

## Installation

1. Install Pygame:
```bash
pip install pygame
```

2. (Optional) Download chess piece images for better visuals:
```bash
python get_pieces.py
```

Note: If `get_pieces.py` downloads SVG files, you'll need to convert them to PNG. You can:
- Use an online SVG to PNG converter
- Install ImageMagick and convert manually
- Or the game will use nice Unicode chess symbols as fallback

## Running the Game

```bash
python chess_game.py
```

## How to Play

1. Click on a white piece to select it
2. Valid moves will be highlighted in green
3. Click on a highlighted square to make your move
4. Click the same piece again or click empty space to deselect
5. The AI (black pieces) will automatically make its move
6. Continue playing until checkmate or stalemate

## Controls

- **Left Click**: Select piece / Make move / Deselect
- **Click same piece**: Deselect current piece
- **Click empty space**: Deselect current piece
- **Close window**: Quit game

## Project Structure

- `chess_game.py` - Main game file containing all game logic
- `get_pieces.py` - Script to download chess piece images
- `pieces/` - Directory for chess piece images (created automatically)
- `README.md` - This file

## Technologies Used

- Python 3.8+
- Pygame for graphics and user interface
- Minimax Algorithm for AI decision making
- Object-Oriented Programming principles

## Future Enhancements

- Improved AI with deeper search depth
- Multiple difficulty levels
- Move undo functionality
- Game state persistence (save/load)
- Sound effects and animations
- Better chess piece graphics
