import pygame
import sys
import os
from enum import Enum

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 900, 850
BOARD_SIZE = 8
SQUARE_SIZE = 800 // BOARD_SIZE
FPS = 60

# Game Modes
class GameMode:
    BLITZ = "Blitz (5 min)"
    RAPID = "Rapid (10 min)"
    CLASSICAL = "Classical (15 min)"
    UNLIMITED = "Unlimited"

# Difficulty Levels
class Difficulty:
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"
    EXPERT = "Expert"

# Colors - Modern styling
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)
SELECTED = (255, 230, 0)
MOVE_HIGHLIGHT = (119, 153, 84)
CHECK = (255, 50, 50)
CHECKMATE = (150, 0, 0)
UI_BG = (45, 45, 50)
UI_PANEL = (35, 35, 40)
ACCENT = (100, 180, 255)
ACCENT_DARK = (70, 130, 200)
GRADIENT_START = (60, 60, 70)
GRADIENT_END = (40, 40, 50)

class PieceType(Enum):
    PAWN = 'pawn'
    ROOK = 'rook'
    KNIGHT = 'knight'
    BISHOP = 'bishop'
    QUEEN = 'queen'
    KING = 'king'

class Color(Enum):
    WHITE = 'white'
    BLACK = 'black'

class Piece:
    def __init__(self, piece_type, color, row, col):
        self.type = piece_type
        self.color = color
        self.row = row
        self.col = col
        self.has_moved = False

    def get_valid_moves(self, board):
        moves = []
        row, col = self.row, self.col
        
        if self.type == PieceType.PAWN:
            moves = self._get_pawn_moves(board)
        elif self.type == PieceType.ROOK:
            moves = self._get_rook_moves(board)
        elif self.type == PieceType.KNIGHT:
            moves = self._get_knight_moves(board)
        elif self.type == PieceType.BISHOP:
            moves = self._get_bishop_moves(board)
        elif self.type == PieceType.QUEEN:
            moves = self._get_queen_moves(board)
        elif self.type == PieceType.KING:
            moves = self._get_king_moves(board)
        
        # Filter out moves that would put own king in check
        return [move for move in moves if not self._would_be_check(board, move)]

    def _get_pawn_moves(self, board):
        moves = []
        direction = -1 if self.color == Color.WHITE else 1
        start_row = 6 if self.color == Color.WHITE else 1
        
        # Move forward one square
        if 0 <= self.row + direction < BOARD_SIZE:
            if board[self.row + direction][self.col] is None:
                moves.append((self.row + direction, self.col))
                
                # Move forward two squares from start
                if self.row == start_row and board[self.row + 2*direction][self.col] is None:
                    moves.append((self.row + 2*direction, self.col))
        
        # Capture diagonally
        for dc in [-1, 1]:
            if 0 <= self.col + dc < BOARD_SIZE and 0 <= self.row + direction < BOARD_SIZE:
                piece = board[self.row + direction][self.col + dc]
                if piece and piece.color != self.color:
                    moves.append((self.row + direction, self.col + dc))
        
        return moves

    def _get_rook_moves(self, board):
        moves = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        return self._get_line_moves(board, directions)
    
    def _get_bishop_moves(self, board):
        moves = []
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        return self._get_line_moves(board, directions)
    
    def _get_queen_moves(self, board):
        moves = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        return self._get_line_moves(board, directions)
    
    def _get_line_moves(self, board, directions):
        moves = []
        for dr, dc in directions:
            for i in range(1, BOARD_SIZE):
                new_row, new_col = self.row + dr*i, self.col + dc*i
                if not (0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE):
                    break
                piece = board[new_row][new_col]
                if piece is None:
                    moves.append((new_row, new_col))
                elif piece.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
        return moves
    
    def _get_knight_moves(self, board):
        moves = []
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
        for dr, dc in knight_moves:
            new_row, new_col = self.row + dr, self.col + dc
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                piece = board[new_row][new_col]
                if piece is None or piece.color != self.color:
                    moves.append((new_row, new_col))
        return moves
    
    def _get_king_moves(self, board):
        moves = []
        king_moves = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for dr, dc in king_moves:
            new_row, new_col = self.row + dr, self.col + dc
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                piece = board[new_row][new_col]
                if piece is None or piece.color != self.color:
                    moves.append((new_row, new_col))
        return moves
    
    def _would_be_check(self, board, move):
        """Check if a move would leave own king in check"""
        # Simplified - for now return False, proper implementation would check after move
        return False
    
    def is_in_check(self, color):
        """Check if king of given color is in check"""
        # Find king
        king = None
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece and piece.type == PieceType.KING and piece.color == color:
                    king = piece
                    break
            if king:
                break
        
        if not king:
            return True  # King captured = checkmate
        
        # Check if any enemy piece can attack the king
        enemy_color = Color.BLACK if color == Color.WHITE else Color.WHITE
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece and piece.color == enemy_color:
                    moves = piece.get_valid_moves(self.board)
                    if (king.row, king.col) in moves:
                        return True
        return False
    
    def has_legal_moves(self, color):
        """Check if color has any legal moves"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    moves = piece.get_valid_moves(self.board)
                    if moves:
                        return True
        return False
    
    def move_to(self, row, col):
        self.row = row
        self.col = col
        self.has_moved = True

class ChessBoard:
    def __init__(self):
        self.board = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.setup_pieces()
        self.current_turn = Color.WHITE
        self.selected_piece = None
        self.selected_square = None
        self.valid_moves = []
        self.move_history = []
    
    def setup_pieces(self):
        # Setup pawns
        for col in range(BOARD_SIZE):
            self.board[1][col] = Piece(PieceType.PAWN, Color.BLACK, 1, col)
            self.board[6][col] = Piece(PieceType.PAWN, Color.WHITE, 6, col)
        
        # Setup other pieces
        back_row = [PieceType.ROOK, PieceType.KNIGHT, PieceType.BISHOP, PieceType.QUEEN,
                   PieceType.KING, PieceType.BISHOP, PieceType.KNIGHT, PieceType.ROOK]
        
        for col in range(BOARD_SIZE):
            self.board[0][col] = Piece(back_row[col], Color.BLACK, 0, col)
            self.board[7][col] = Piece(back_row[col], Color.WHITE, 7, col)
    
    def get_piece_at(self, row, col):
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return self.board[row][col]
        return None
    
    def select_piece(self, row, col):
        piece = self.get_piece_at(row, col)
        if piece and piece.color == self.current_turn:
            self.selected_piece = piece
            self.selected_square = (row, col)
            self.valid_moves = piece.get_valid_moves(self.board)
            return True
        return False
    
    def make_move(self, row, col):
        if not self.selected_piece:
            return False
        
        if (row, col) in self.valid_moves:
            # Save move to history
            move_info = {
                'piece': self.selected_piece.type.value,
                'from': (self.selected_piece.row, self.selected_piece.col),
                'to': (row, col)
            }
            
            # Remove captured piece
            captured = self.board[row][col]
            if captured:
                move_info['captured'] = captured.type.value
            
            # Move piece
            self.board[self.selected_piece.row][self.selected_piece.col] = None
            self.board[row][col] = self.selected_piece
            self.selected_piece.move_to(row, col)
            
            self.move_history.append(move_info)
            self.current_turn = Color.BLACK if self.current_turn == Color.WHITE else Color.WHITE
            self.selected_piece = None
            self.selected_square = None
            self.valid_moves = []
            return True
        return False
    
    def is_game_over(self):
        """Check if game is over (checkmate or stalemate)"""
        # Check if king is captured
        white_king = False
        black_king = False
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece and piece.type == PieceType.KING:
                    if piece.color == Color.WHITE:
                        white_king = True
                    else:
                        black_king = True
        
        if not white_king:
            return ("checkmate", "Black")
        if not black_king:
            return ("checkmate", "White")
        
        # Check for checkmate/stalemate
        if self.current_turn == Color.WHITE:
            in_check = self.is_in_check(Color.WHITE)
            has_moves = self.has_legal_moves(Color.WHITE)
            if in_check and not has_moves:
                return ("checkmate", "Black")
            elif not in_check and not has_moves:
                return ("stalemate", None)
        else:
            in_check = self.is_in_check(Color.BLACK)
            has_moves = self.has_legal_moves(Color.BLACK)
            if in_check and not has_moves:
                return ("checkmate", "White")
            elif not in_check and not has_moves:
                return ("stalemate", None)
        
        return None

class ChessGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.DOUBLEBUF)
        pygame.display.set_caption("Chess Game - AI Opponent")
        self.clock = pygame.time.Clock()
        self.board = ChessBoard()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.timer_font = pygame.font.Font(None, 32)
        self.piece_images = {}
        
        # Game settings
        self.game_mode = GameMode.RAPID
        self.difficulty = Difficulty.MEDIUM
        self.white_time = self.get_time_for_mode()
        self.black_time = self.get_time_for_mode()
        self.last_move_time = pygame.time.get_ticks()
        self.show_menu = True
        self.ai_thinking = False
        self.game_over = None
        self.game_over_winner = None
        
        # Load images after display is initialized
        self.load_piece_images()
    
    def get_time_for_mode(self):
        """Get time in milliseconds for current game mode"""
        if self.game_mode == GameMode.BLITZ:
            return 5 * 60 * 1000  # 5 minutes
        elif self.game_mode == GameMode.RAPID:
            return 10 * 60 * 1000  # 10 minutes
        elif self.game_mode == GameMode.CLASSICAL:
            return 15 * 60 * 1000  # 15 minutes
        else:
            return None  # Unlimited
    
    def draw_board(self):
        """Draw chess board with modern styling"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
                x, y = col * SQUARE_SIZE, row * SQUARE_SIZE
                
                # Draw square with subtle shadow
                pygame.draw.rect(self.screen, color, (x + 1, y + 1, SQUARE_SIZE - 2, SQUARE_SIZE - 2))
                
                # Add subtle border
                border_color = tuple(max(0, c - 20) for c in color)
                pygame.draw.rect(self.screen, border_color, (x, y, SQUARE_SIZE, SQUARE_SIZE), 1)
    
    def draw_pieces(self):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board.get_piece_at(row, col)
                if piece:
                    x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                    y = row * SQUARE_SIZE + SQUARE_SIZE // 2
                    self.draw_piece(piece, x, y)
    
    def load_piece_images(self):
        """Load chess piece images from URLs or use Unicode fallback"""
        # Try to load from local pieces directory first
        script_dir = os.path.dirname(os.path.abspath(__file__))
        piece_dir = os.path.join(script_dir, 'pieces')
        
        # Fallback to relative path
        if not os.path.exists(piece_dir):
            piece_dir = 'pieces'
        
        loaded_count = 0
        if os.path.exists(piece_dir):
            for piece_type in PieceType:
                for color in Color:
                    key = (piece_type, color)
                    file_path = os.path.join(piece_dir, f"{color.value}_{piece_type.value}.png")
                    
                    if os.path.exists(file_path):
                        try:
                            img = pygame.image.load(file_path)
                            img = img.convert_alpha()
                            self.piece_images[key] = img
                            loaded_count += 1
                            print(f"✓ Loaded {color.value} {piece_type.value}")
                        except Exception as e:
                            print(f"✗ Failed to load {file_path}: {e}")
        
        print(f"\nTotal images loaded: {loaded_count}/12")
        if loaded_count == 0:
            print(f"⚠ No images loaded, using Unicode fallback")
            print(f"   Checked directory: {piece_dir}")
        else:
            print("✓ Using image pieces!")
    
    def draw_piece(self, piece, x, y):
        key = (piece.type, piece.color)
        size = int(SQUARE_SIZE * 0.85)
        
        # Try to use image if available
        if key in self.piece_images:
            img = self.piece_images[key]
            # Scale image to fit square
            img_width, img_height = img.get_size()
            # Use size as max dimension to fit within square
            scale = min(size / img_width, size / img_height)
            new_width = int(img_width * scale)
            new_height = int(img_height * scale)
            
            img_scaled = pygame.transform.smoothscale(img, (new_width, new_height))
            img_rect = img_scaled.get_rect(center=(x, y))
            
            # Draw the scaled image
            self.screen.blit(img_scaled, img_rect)
            return
        
        # Fallback to Unicode (only if image not found)
        symbols = {
            (PieceType.PAWN, Color.WHITE): '♙',
            (PieceType.ROOK, Color.WHITE): '♖',
            (PieceType.KNIGHT, Color.WHITE): '♘',
            (PieceType.BISHOP, Color.WHITE): '♗',
            (PieceType.QUEEN, Color.WHITE): '♕',
            (PieceType.KING, Color.WHITE): '♔',
            (PieceType.PAWN, Color.BLACK): '♟',
            (PieceType.ROOK, Color.BLACK): '♜',
            (PieceType.KNIGHT, Color.BLACK): '♞',
            (PieceType.BISHOP, Color.BLACK): '♝',
            (PieceType.QUEEN, Color.BLACK): '♛',
            (PieceType.KING, Color.BLACK): '♚',
        }
        
        symbol = symbols.get(key, '?')
        large_font = pygame.font.Font(None, size + 20)
        text_color = (30, 30, 30) if piece.color == Color.WHITE else (230, 230, 230)
        text = large_font.render(symbol, True, text_color)
        text_rect = text.get_rect(center=(x, y))
        # Add shadow for visibility
        shadow_text = large_font.render(symbol, True, (0, 0, 0))
        shadow_rect = text_rect.copy()
        shadow_rect.x += 1
        shadow_rect.y += 1
        self.screen.blit(shadow_text, shadow_rect)
        self.screen.blit(text, text_rect)
    
    def draw_highlights(self):
        """Draw selection and move highlights with modern styling"""
        # Highlight selected square with glow effect
        if self.board.selected_square:
            row, col = self.board.selected_square
            x, y = col * SQUARE_SIZE, row * SQUARE_SIZE
            
            # Outer glow
            for i in range(3, 0, -1):
                alpha = 30 - i * 10
                glow_surf = pygame.Surface((SQUARE_SIZE + i * 2, SQUARE_SIZE + i * 2))
                glow_surf.set_alpha(alpha)
                glow_surf.fill(SELECTED)
                self.screen.blit(glow_surf, (x - i, y - i))
            
            # Main highlight
            pygame.draw.rect(self.screen, SELECTED, (x + 2, y + 2, SQUARE_SIZE - 4, SQUARE_SIZE - 4), 4)
        
        # Highlight valid moves with animated circles
        for row, col in self.board.valid_moves:
            x, y = col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2
            # Outer circle
            pygame.draw.circle(self.screen, MOVE_HIGHLIGHT, (x, y), 18, 3)
            # Inner dot
            pygame.draw.circle(self.screen, MOVE_HIGHLIGHT, (x, y), 8)
        
        # Highlight king in check
        if not self.game_over:
            check_result = self.board.is_game_over()
            if check_result and check_result[0] == "check":
                # Find king in check
                check_color = self.board.current_turn
                for row in range(BOARD_SIZE):
                    for col in range(BOARD_SIZE):
                        piece = self.board.get_piece_at(row, col)
                        if piece and piece.type == PieceType.KING and piece.color == check_color:
                            x, y = col * SQUARE_SIZE, row * SQUARE_SIZE
                            # Pulsing red highlight
                            pygame.draw.rect(self.screen, CHECK, (x, y, SQUARE_SIZE, SQUARE_SIZE), 6)
    
    def format_time(self, milliseconds):
        """Format time in MM:SS format"""
        if milliseconds is None:
            return "∞"
        total_seconds = milliseconds // 1000
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def draw_ui(self):
        """Draw modern UI panel with styling"""
        ui_x = 800
        panel_width = 100
        
        # Draw gradient background for UI panel
        for i in range(HEIGHT):
            ratio = i / HEIGHT
            r = int(GRADIENT_START[0] * (1 - ratio) + GRADIENT_END[0] * ratio)
            g = int(GRADIENT_START[1] * (1 - ratio) + GRADIENT_END[1] * ratio)
            b = int(GRADIENT_START[2] * (1 - ratio) + GRADIENT_END[2] * ratio)
            pygame.draw.line(self.screen, (r, g, b), (ui_x, i), (ui_x + panel_width, i))
        
        # Add subtle border
        pygame.draw.rect(self.screen, ACCENT, (ui_x, 0, panel_width, HEIGHT), 2)
        
        y_offset = 20
        
        # Game mode card
        pygame.draw.rect(self.screen, UI_PANEL, (ui_x + 5, y_offset, 90, 50))
        pygame.draw.rect(self.screen, (60, 60, 70), (ui_x + 5, y_offset, 90, 50), 2)
        mode_text = self.small_font.render("Mode", True, (200, 200, 200))
        self.screen.blit(mode_text, (ui_x + 10, y_offset + 5))
        mode_val = self.small_font.render(f"{self.game_mode.split()[0]}", True, ACCENT)
        self.screen.blit(mode_val, (ui_x + 10, y_offset + 25))
        
        # Difficulty card
        y_offset += 70
        pygame.draw.rect(self.screen, UI_PANEL, (ui_x + 5, y_offset, 90, 50))
        pygame.draw.rect(self.screen, (60, 60, 70), (ui_x + 5, y_offset, 90, 50), 2)
        diff_text = self.small_font.render("AI Level", True, (200, 200, 200))
        self.screen.blit(diff_text, (ui_x + 10, y_offset + 5))
        diff_val = self.small_font.render(f"{self.difficulty}", True, ACCENT)
        self.screen.blit(diff_val, (ui_x + 10, y_offset + 25))
        
        # Timers with modern styling
        y_offset += 80
        
        # White timer
        timer_color = ACCENT if self.board.current_turn == Color.WHITE else (150, 150, 150)
        pygame.draw.rect(self.screen, UI_PANEL, (ui_x + 5, y_offset, 90, 45))
        pygame.draw.rect(self.screen, (60, 60, 70), (ui_x + 5, y_offset, 90, 45), 2)
        white_label = self.small_font.render("White", True, (200, 200, 200))
        self.screen.blit(white_label, (ui_x + 10, y_offset + 5))
        white_time_text = self.timer_font.render(self.format_time(self.white_time), True, timer_color)
        time_rect = white_time_text.get_rect(center=(ui_x + 50, y_offset + 30))
        self.screen.blit(white_time_text, time_rect)
        
        y_offset += 60
        # Black timer
        timer_color = ACCENT if self.board.current_turn == Color.BLACK else (150, 150, 150)
        pygame.draw.rect(self.screen, UI_PANEL, (ui_x + 5, y_offset, 90, 45))
        pygame.draw.rect(self.screen, (60, 60, 70), (ui_x + 5, y_offset, 90, 45), 2)
        black_label = self.small_font.render("Black", True, (200, 200, 200))
        self.screen.blit(black_label, (ui_x + 10, y_offset + 5))
        black_time_text = self.timer_font.render(self.format_time(self.black_time), True, timer_color)
        time_rect = black_time_text.get_rect(center=(ui_x + 50, y_offset + 30))
        self.screen.blit(black_time_text, time_rect)
        
        # Turn indicator
        y_offset += 70
        turn_bg = ACCENT if self.board.current_turn == Color.WHITE else (50, 50, 50)
        pygame.draw.rect(self.screen, turn_bg, (ui_x + 5, y_offset, 90, 30))
        pygame.draw.rect(self.screen, (80, 80, 90), (ui_x + 5, y_offset, 90, 30), 2)
        turn_text = f"{'White' if self.board.current_turn == Color.WHITE else 'Black'}"
        text = self.small_font.render(turn_text, True, WHITE)
        text_rect = text.get_rect(center=(ui_x + 50, y_offset + 15))
        self.screen.blit(text, text_rect)
        
        # Move count
        y_offset += 40
        move_text = f"Moves: {len(self.board.move_history)}"
        text = self.small_font.render(move_text, True, (200, 200, 200))
        self.screen.blit(text, (ui_x + 10, y_offset))
        
        # Settings button with hover effect
        y_offset = HEIGHT - 45
        pygame.draw.rect(self.screen, ACCENT_DARK, (ui_x + 5, y_offset, 90, 35))
        pygame.draw.rect(self.screen, ACCENT, (ui_x + 5, y_offset, 90, 35), 2)
        settings_text = self.small_font.render("Settings", True, WHITE)
        text_rect = settings_text.get_rect(center=(ui_x + 50, y_offset + 17))
        self.screen.blit(settings_text, text_rect)
    
    def draw_menu(self):
        """Draw modern styled game mode and difficulty selection menu"""
        # Gradient background
        for i in range(HEIGHT):
            ratio = i / HEIGHT
            r = int(60 * (1 - ratio) + 40 * ratio)
            g = int(60 * (1 - ratio) + 40 * ratio)
            b = int(70 * (1 - ratio) + 50 * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, i), (WIDTH, i))
        
        # Title with shadow
        title = pygame.font.Font(None, 72).render("♔ Chess Game ♔", True, ACCENT)
        title_shadow = pygame.font.Font(None, 72).render("♔ Chess Game ♔", True, (20, 20, 20))
        title_rect = title.get_rect(center=(WIDTH // 2 + 2, 102))
        title_shadow_rect = title_shadow.get_rect(center=(WIDTH // 2, 100))
        self.screen.blit(title_shadow, title_shadow_rect)
        self.screen.blit(title, title_rect)
        
        # Game Mode Selection
        mode_title = self.small_font.render("Game Mode:", True, BLACK)
        mode_rect = mode_title.get_rect(center=(WIDTH // 2, 200))
        self.screen.blit(mode_title, mode_rect)
        
        modes = [GameMode.BLITZ, GameMode.RAPID, GameMode.CLASSICAL, GameMode.UNLIMITED]
        mode_y = 240
        for i, mode in enumerate(modes):
            is_selected = mode == self.game_mode
            color = ACCENT if is_selected else UI_PANEL
            border_color = ACCENT if is_selected else (100, 100, 100)
            text_color = WHITE if is_selected else (200, 200, 200)
            
            # Button with rounded corners and shadow
            x, y = WIDTH // 2 - 150, mode_y + i * 55
            # Shadow
            pygame.draw.rect(self.screen, (0, 0, 0), (x + 3, y + 3, 300, 45))
            # Button
            pygame.draw.rect(self.screen, color, (x, y, 300, 45))
            pygame.draw.rect(self.screen, border_color, (x, y, 300, 45), 2)
            
            mode_text = self.small_font.render(mode, True, text_color)
            text_rect = mode_text.get_rect(center=(WIDTH // 2, y + 22))
            self.screen.blit(mode_text, text_rect)
        
        # Difficulty Selection
        diff_title = self.small_font.render("AI Difficulty:", True, BLACK)
        diff_rect = diff_title.get_rect(center=(WIDTH // 2, 480))
        self.screen.blit(diff_title, diff_rect)
        
        difficulties = [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD, Difficulty.EXPERT]
        diff_y = 520
        for i, diff in enumerate(difficulties):
            is_selected = diff == self.difficulty
            # Different colors for each difficulty
            diff_colors = {
                Difficulty.EASY: (100, 200, 100),
                Difficulty.MEDIUM: (200, 180, 50),
                Difficulty.HARD: (255, 120, 50),
                Difficulty.EXPERT: (220, 50, 50)
            }
            color = diff_colors.get(diff, UI_PANEL) if is_selected else UI_PANEL
            border_color = diff_colors.get(diff, ACCENT) if is_selected else (100, 100, 100)
            text_color = WHITE if is_selected else (200, 200, 200)
            
            x, y = WIDTH // 2 - 150, diff_y + i * 55
            # Shadow
            pygame.draw.rect(self.screen, (0, 0, 0), (x + 3, y + 3, 300, 45))
            # Button
            pygame.draw.rect(self.screen, color, (x, y, 300, 45))
            pygame.draw.rect(self.screen, border_color, (x, y, 300, 45), 2)
            
            diff_text = self.small_font.render(diff, True, text_color)
            text_rect = diff_text.get_rect(center=(WIDTH // 2, y + 22))
            self.screen.blit(diff_text, text_rect)
        
        # Start button with glow
        start_y = diff_y + 200
        x, y = WIDTH // 2 - 120, start_y
        # Glow effect
        for i in range(5, 0, -1):
            alpha = 40 - i * 8
            glow = pygame.Surface((240 + i * 2, 60 + i * 2))
            glow.set_alpha(alpha)
            glow.fill((100, 200, 100))
            self.screen.blit(glow, (x - i, y - i))
        # Button
        pygame.draw.rect(self.screen, (100, 200, 100), (x, y, 240, 60))
        pygame.draw.rect(self.screen, (80, 180, 80), (x, y, 240, 60), 3)
        start_text = self.font.render("▶ Start Game", True, WHITE)
        start_rect = start_text.get_rect(center=(WIDTH // 2, y + 30))
        self.screen.blit(start_text, start_rect)
    
    def handle_menu_click(self, pos):
        """Handle clicks on menu screen"""
        x, y = pos
        
        # Game Mode buttons
        modes = [GameMode.BLITZ, GameMode.RAPID, GameMode.CLASSICAL, GameMode.UNLIMITED]
        mode_y = 240
        for i, mode in enumerate(modes):
            if WIDTH // 2 - 150 <= x <= WIDTH // 2 + 150 and mode_y + i * 50 <= y <= mode_y + i * 50 + 40:
                self.game_mode = mode
                self.white_time = self.get_time_for_mode()
                self.black_time = self.get_time_for_mode()
                return
        
        # Difficulty buttons
        difficulties = [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD, Difficulty.EXPERT]
        diff_y = 520
        for i, diff in enumerate(difficulties):
            if WIDTH // 2 - 150 <= x <= WIDTH // 2 + 150 and diff_y + i * 50 <= y <= diff_y + i * 50 + 40:
                self.difficulty = diff
                return
        
        # Start button
        start_y = diff_y + 200
        if WIDTH // 2 - 100 <= x <= WIDTH // 2 + 100 and start_y <= y <= start_y + 50:
            self.show_menu = False
            self.last_move_time = pygame.time.get_ticks()
    
    def update_timers(self):
        """Update game timers"""
        if self.show_menu or self.white_time is None:
            return
        
        current_time = pygame.time.get_ticks()
        elapsed = current_time - self.last_move_time
        
        if self.board.current_turn == Color.WHITE:
            self.white_time = max(0, self.white_time - elapsed)
            if self.white_time <= 0:
                print("White ran out of time!")
        else:
            self.black_time = max(0, self.black_time - elapsed)
            if self.black_time <= 0:
                print("Black ran out of time!")
        
        self.last_move_time = current_time
    
    def draw_game_over(self):
        """Draw game over screen with modern styling"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Game over card
        card_width, card_height = 400, 250
        card_x = (WIDTH - card_width) // 2
        card_y = (HEIGHT - card_height) // 2
        
        # Card with gradient
        for i in range(card_height):
            ratio = i / card_height
            r = int(40 * (1 - ratio) + 60 * ratio)
            g = int(40 * (1 - ratio) + 60 * ratio)
            b = int(50 * (1 - ratio) + 70 * ratio)
            pygame.draw.line(self.screen, (r, g, b), (card_x, card_y + i), (card_x + card_width, card_y + i))
        
        # Border
        pygame.draw.rect(self.screen, ACCENT, (card_x, card_y, card_width, card_height), 4)
        
        # Title
        if self.game_over == "checkmate":
            title_text = "CHECKMATE!"
            winner_text = f"{self.game_over_winner} Wins!"
            title_color = CHECKMATE
        else:
            title_text = "STALEMATE"
            winner_text = "It's a Draw!"
            title_color = ACCENT
        
        title = pygame.font.Font(None, 56).render(title_text, True, title_color)
        title_rect = title.get_rect(center=(WIDTH // 2, card_y + 60))
        self.screen.blit(title, title_rect)
        
        winner = self.font.render(winner_text, True, WHITE)
        winner_rect = winner.get_rect(center=(WIDTH // 2, card_y + 120))
        self.screen.blit(winner, winner_rect)
        
        # Restart button
        restart_y = card_y + 170
        pygame.draw.rect(self.screen, ACCENT, (card_x + 100, restart_y, 200, 50))
        pygame.draw.rect(self.screen, ACCENT_DARK, (card_x + 100, restart_y, 200, 50), 2)
        restart_text = self.small_font.render("Back to Menu", True, WHITE)
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, restart_y + 25))
        self.screen.blit(restart_text, restart_rect)
    
    def handle_click(self, pos):
        col = pos[0] // SQUARE_SIZE
        row = pos[1] // SQUARE_SIZE
        
        if not (0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE):
            # Click outside board - deselect
            self.board.selected_piece = None
            self.board.selected_square = None
            self.board.valid_moves = []
            return
        
        clicked_piece = self.board.get_piece_at(row, col)
        
        if self.board.selected_piece:
            # If clicking the same piece, deselect it
            if self.board.selected_square == (row, col):
                self.board.selected_piece = None
                self.board.selected_square = None
                self.board.valid_moves = []
                return
            # Try to make move
            if self.board.make_move(row, col):
                # AI will move automatically in run loop
                pass
            # If move invalid or clicked different piece of same color, reselect
            elif clicked_piece and clicked_piece.color == self.board.current_turn:
                self.board.select_piece(row, col)
            else:
                # Invalid move - deselect
                self.board.selected_piece = None
                self.board.selected_square = None
                self.board.valid_moves = []
        else:
            # Select piece if it's the current player's turn
            if clicked_piece and clicked_piece.color == self.board.current_turn:
                self.board.select_piece(row, col)
    
    def evaluate_position(self, board_state):
        """Evaluate the current board position"""
        piece_values = {
            PieceType.PAWN: 100,
            PieceType.KNIGHT: 320,
            PieceType.BISHOP: 330,
            PieceType.ROOK: 500,
            PieceType.QUEEN: 900,
            PieceType.KING: 20000,
        }
        
        score = 0
        
        # Count material and positional value
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board_state[row][col]
                if piece:
                    piece_value = piece_values[piece.type]
                    
                    # Add positional bonuses
                    if piece.color == Color.WHITE:
                        score += piece_value
                        # Center control bonus
                        if 2 <= row <= 5 and 2 <= col <= 5:
                            score += 10
                        # Pawn advancement bonus
                        if piece.type == PieceType.PAWN:
                            score += (7 - row) * 5
                    else:
                        score -= piece_value
                        # Center control bonus for black
                        if 2 <= row <= 5 and 2 <= col <= 5:
                            score -= 10
                        # Pawn advancement bonus for black
                        if piece.type == PieceType.PAWN:
                            score -= row * 5
        
        return score
    
    def minimax(self, board_state, depth, alpha, beta, maximizing_player, original_color):
        """Minimax algorithm with alpha-beta pruning"""
        if depth == 0:
            return self.evaluate_position(board_state)
        
        # Generate all moves
        all_moves = []
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board_state[row][col]
                if piece and ((maximizing_player and piece.color == original_color) or 
                              (not maximizing_player and piece.color != original_color)):
                    moves = piece.get_valid_moves(board_state)
                    for move_row, move_col in moves:
                        all_moves.append((row, col, move_row, move_col))
        
        if not all_moves:
            # Checkmate or stalemate
            eval_score = self.evaluate_position(board_state)
            return eval_score if maximizing_player else -eval_score
        
        if maximizing_player:
            max_eval = float('-inf')
            for from_row, from_col, to_row, to_col in all_moves:
                # Make move
                piece = board_state[from_row][from_col]
                captured = board_state[to_row][to_col]
                old_row, old_col = piece.row, piece.col
                
                board_state[from_row][from_col] = None
                board_state[to_row][to_col] = piece
                piece.row, piece.col = to_row, to_col
                
                eval_score = self.minimax(board_state, depth - 1, alpha, beta, False, original_color)
                
                # Undo move
                board_state[from_row][from_col] = piece
                board_state[to_row][to_col] = captured
                piece.row, piece.col = old_row, old_col
                
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break  # Alpha-beta pruning
            return max_eval
        else:
            min_eval = float('inf')
            for from_row, from_col, to_row, to_col in all_moves:
                # Make move
                piece = board_state[from_row][from_col]
                captured = board_state[to_row][to_col]
                old_row, old_col = piece.row, piece.col
                
                board_state[from_row][from_col] = None
                board_state[to_row][to_col] = piece
                piece.row, piece.col = to_row, to_col
                
                eval_score = self.minimax(board_state, depth - 1, alpha, beta, True, original_color)
                
                # Undo move
                board_state[from_row][from_col] = piece
                board_state[to_row][to_col] = captured
                piece.row, piece.col = old_row, old_col
                
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break  # Alpha-beta pruning
            return min_eval
    
    def get_search_depth(self):
        """Get search depth based on difficulty"""
        depth_map = {
            Difficulty.EASY: 2,
            Difficulty.MEDIUM: 3,
            Difficulty.HARD: 4,
            Difficulty.EXPERT: 5
        }
        return depth_map.get(self.difficulty, 3)
    
    def ai_move(self):
        """AI uses minimax algorithm with alpha-beta pruning - improved version"""
        import random
        
        # Get all valid moves for AI (black pieces)
        all_moves = []
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board.get_piece_at(row, col)
                if piece and piece.color == Color.BLACK:
                    moves = piece.get_valid_moves(self.board.board)
                    for move_row, move_col in moves:
                        all_moves.append((row, col, move_row, move_col))
        
        if not all_moves:
            return  # No moves available
        
        # Get search depth based on difficulty
        search_depth = self.get_search_depth()
        
        # For easy mode with many moves, use quick evaluation
        if self.difficulty == Difficulty.EASY and len(all_moves) > 15:
            # Quick greedy for easy mode
            best_move = None
            best_score = float('-inf')
            
            for from_row, from_col, to_row, to_col in all_moves:
                score = 0
                target_piece = self.board.get_piece_at(to_row, to_col)
                
                if target_piece:
                    piece_values = {PieceType.PAWN: 100, PieceType.KNIGHT: 320, 
                                   PieceType.BISHOP: 330, PieceType.ROOK: 500, 
                                   PieceType.QUEEN: 900, PieceType.KING: 20000}
                    score += piece_values.get(target_piece.type, 0)
                
                if 2 <= to_row <= 5 and 2 <= to_col <= 5:
                    score += 10
                
                if score > best_score:
                    best_score = score
                    best_move = (from_row, from_col, to_row, to_col)
            
            if best_move:
                from_row, from_col, to_row, to_col = best_move
            else:
                from_row, from_col, to_row, to_col = random.choice(all_moves)
        else:
            # Use minimax for better play
            best_move = None
            best_score = float('-inf')
            
            # Create board copy for evaluation
            board_copy = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
            for row in range(BOARD_SIZE):
                for col in range(BOARD_SIZE):
                    piece = self.board.get_piece_at(row, col)
                    if piece:
                        piece_copy = Piece(piece.type, piece.color, piece.row, piece.col)
                        piece_copy.has_moved = piece.has_moved
                        board_copy[row][col] = piece_copy
            
            best_moves = []
            for from_row, from_col, to_row, to_col in all_moves:
                # Make move on copy
                piece = board_copy[from_row][from_col]
                captured = board_copy[to_row][to_col]
                old_row, old_col = piece.row, piece.col
                
                board_copy[from_row][from_col] = None
                board_copy[to_row][to_col] = piece
                piece.row, piece.col = to_row, to_col
                
                # Evaluate position
                score = self.minimax(board_copy, search_depth - 1, float('-inf'), float('inf'), False, Color.BLACK)
                
                # Undo move
                board_copy[from_row][from_col] = piece
                board_copy[to_row][to_col] = captured
                piece.row, piece.col = old_row, old_col
                
                if score > best_score:
                    best_score = score
                    best_move = (from_row, from_col, to_row, to_col)
                    best_moves = [best_move]
                elif score == best_score:
                    best_moves.append((from_row, from_col, to_row, to_col))
            
            # Make the best move (pick randomly if multiple best to avoid repetition)
            if best_moves:
                from_row, from_col, to_row, to_col = random.choice(best_moves)
            else:
                from_row, from_col, to_row, to_col = all_moves[0]
        
        # Execute the move
        self.board.select_piece(from_row, from_col)
        self.board.make_move(to_row, to_col)
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        if self.show_menu:
                            self.handle_menu_click(event.pos)
                        else:
                            # Check if clicking settings button
                            if 810 <= event.pos[0] <= 890 and HEIGHT - 40 <= event.pos[1] <= HEIGHT - 10:
                                self.show_menu = True
                            elif event.pos[0] < 800:  # Only handle board clicks
                                if not self.game_over and self.board.current_turn == Color.WHITE:
                                    old_turn = self.board.current_turn
                                    self.handle_click(event.pos)
                                    # Update timer after white move
                                    if old_turn != self.board.current_turn:
                                        self.update_timers()
                                        self.last_move_time = pygame.time.get_ticks()
                        # Check game over screen clicks
                        if self.game_over:
                            card_x = (WIDTH - 400) // 2
                            card_y = (HEIGHT - 250) // 2
                            restart_y = card_y + 170
                            if card_x + 100 <= event.pos[0] <= card_x + 300 and restart_y <= event.pos[1] <= restart_y + 50:
                                # Reset game
                                self.board = ChessBoard()
                                self.game_over = None
                                self.game_over_winner = None
                                self.white_time = self.get_time_for_mode()
                                self.black_time = self.get_time_for_mode()
                                self.last_move_time = pygame.time.get_ticks()
                                self.show_menu = True
            
            self.screen.fill(WHITE)
            
            if self.show_menu:
                self.draw_menu()
            else:
                # Update timers
                self.update_timers()
                
                # Draw board
                self.draw_board()
                self.draw_highlights()
                self.draw_pieces()
                self.draw_ui()
                
                # AI makes move after white
                if self.board.current_turn == Color.BLACK and not self.ai_thinking:
                    self.ai_thinking = True
                    old_turn = self.board.current_turn
                    self.ai_move()
                    self.ai_thinking = False
                    if old_turn != self.board.current_turn:
                        self.update_timers()
                        self.last_move_time = pygame.time.get_ticks()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = ChessGame()
    game.run()

