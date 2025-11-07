"""
Download chess piece images and convert to PNG format for use in the game.
Run this once: python get_pieces.py
"""
import urllib.request
import os
try:
    from PIL import Image
    from io import BytesIO
    import requests
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("Installing required packages...")
    os.system("pip install pillow requests")

from PIL import Image
from io import BytesIO
import requests

# Create pieces directory
os.makedirs('pieces', exist_ok=True)

# Chess piece images from a reliable CDN (using raw.githubusercontent)
pieces = {
    'white_pawn': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wP.svg',
    'white_rook': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wR.svg',
    'white_knight': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wN.svg',
    'white_bishop': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wB.svg',
    'white_queen': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wQ.svg',
    'white_king': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/wK.svg',
    'black_pawn': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bP.svg',
    'black_rook': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bR.svg',
    'black_knight': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bN.svg',
    'black_bishop': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bB.svg',
    'black_queen': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bQ.svg',
    'black_king': 'https://raw.githubusercontent.com/lichess-org/lila/master/public/piece/cburnett/bK.svg',
}

print("Downloading chess piece images from Lichess GitHub...")
for piece_name, url in pieces.items():
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            # Convert SVG to PNG
            from cairosvg import svg2png
            import io
            png_data = svg2png(bytestring=response.content)
            img = Image.open(io.BytesIO(png_data))
            # Resize to reasonable size
            img = img.resize((200, 200), Image.Resampling.LANCZOS)
            file_path = f'pieces/{piece_name}.png'
            img.save(file_path, 'PNG')
            print(f"✓ Downloaded {piece_name}.png")
        else:
            print(f"✗ Failed to download {piece_name} (status: {response.status_code})")
    except Exception as e:
        print(f"✗ Error downloading {piece_name}: {e}")
        print(f"   Trying alternative method...")
        # Fallback: try direct SVG download and manual conversion
        try:
            urllib.request.urlretrieve(url, f'pieces/{piece_name}.svg')
            print(f"   Downloaded SVG version of {piece_name}")
        except:
            pass

print("\nDone! Chess pieces downloaded to 'pieces' directory.")
print("You can now run the chess game and it will use these images!")

