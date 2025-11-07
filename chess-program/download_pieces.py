"""
Script to download chess piece images from a public source.
Run this once to download the pieces.
"""
import urllib.request
import os

# Create pieces directory
os.makedirs('pieces', exist_ok=True)

# Chess piece images from a public source (using chess pieces from a CDN)
pieces = {
    'white_pawn': 'https://upload.wikimedia.org/wikipedia/commons/4/45/Chess_plt45.svg',
    'white_rook': 'https://upload.wikimedia.org/wikipedia/commons/7/72/Chess_rlt45.svg',
    'white_knight': 'https://upload.wikimedia.org/wikipedia/commons/7/70/Chess_nlt45.svg',
    'white_bishop': 'https://upload.wikimedia.org/wikipedia/commons/b/b1/Chess_blt45.svg',
    'white_queen': 'https://upload.wikimedia.org/wikipedia/commons/1/15/Chess_qlt45.svg',
    'white_king': 'https://upload.wikimedia.org/wikipedia/commons/4/42/Chess_klt45.svg',
    'black_pawn': 'https://upload.wikimedia.org/wikipedia/commons/c/c7/Chess_pdt45.svg',
    'black_rook': 'https://upload.wikimedia.org/wikipedia/commons/f/ff/Chess_rdt45.svg',
    'black_knight': 'https://upload.wikimedia.org/wikipedia/commons/e/ef/Chess_ndt45.svg',
    'black_bishop': 'https://upload.wikimedia.org/wikipedia/commons/9/98/Chess_bdt45.svg',
    'black_queen': 'https://upload.wikimedia.org/wikipedia/commons/4/47/Chess_qdt45.svg',
    'black_king': 'https://upload.wikimedia.org/wikipedia/commons/f/f0/Chess_kdt45.svg',
}

print("Downloading chess piece images...")
for piece_name, url in pieces.items():
    try:
        file_path = f'pieces/{piece_name}.svg'
        urllib.request.urlretrieve(url, file_path)
        print(f"Downloaded {piece_name}")
    except Exception as e:
        print(f"Error downloading {piece_name}: {e}")

print("Done! Chess pieces downloaded to 'pieces' directory.")

