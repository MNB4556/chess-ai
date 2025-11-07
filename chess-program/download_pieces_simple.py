"""
Simple script to download chess piece PNG images.
Run: python download_pieces_simple.py
"""
import urllib.request
import os

os.makedirs('pieces', exist_ok=True)

# Using a CDN that serves PNG chess pieces directly
base_url = "https://images.chesscomfiles.com/chess-themes/pieces/neo/150/"
pieces = {
    'white_pawn': 'wp.png',
    'white_rook': 'wr.png',
    'white_knight': 'wn.png',
    'white_bishop': 'wb.png',
    'white_queen': 'wq.png',
    'white_king': 'wk.png',
    'black_pawn': 'bp.png',
    'black_rook': 'br.png',
    'black_knight': 'bn.png',
    'black_bishop': 'bb.png',
    'black_queen': 'bq.png',
    'black_king': 'bk.png',
}

print("Downloading chess piece images...")
for name, filename in pieces.items():
    try:
        url = base_url + filename
        file_path = f'pieces/{name}.png'
        urllib.request.urlretrieve(url, file_path)
        print(f"✓ Downloaded {name}.png")
    except Exception as e:
        print(f"✗ Failed to download {name}: {e}")

print("\nDone! If downloads failed, the game will use nice Unicode chess symbols instead.")

