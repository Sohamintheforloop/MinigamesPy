import pygame
import sys

# ----- Game constants -----
HUMAN = "X"
AI = "O"
EMPTY = " "

WIDTH, HEIGHT = 400, 500
BOARD_SIZE = 300
BOARD_TOP = 80
BOARD_LEFT = (WIDTH - BOARD_SIZE) // 2
CELL_SIZE = BOARD_SIZE // 3

BG_COLOR = (240, 240, 240)
LINE_COLOR = (0, 0, 0)
X_COLOR = (200, 0, 0)
O_COLOR = (0, 0, 200)
TEXT_COLOR = (0, 0, 0)
BUTTON_COLOR = (200, 200, 200)


class TicTacToePygame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tic Tac Toe - Minimax AI")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 80)
        self.small_font = pygame.font.SysFont(None, 28)

        self.board = [EMPTY] * 9
        self.game_over = False
        self.status_text = "Your turn (X)"

        # Predefine reset button rect
        self.reset_rect = pygame.Rect(
            WIDTH // 2 - 60,
            BOARD_TOP + BOARD_SIZE + 30,
            120,
            40
        )

    # ---------- Game logic ----------

    def reset_game(self):
        self.board = [EMPTY] * 9
        self.game_over = False
        self.status_text = "Your turn (X)"

    def check_winner(self, board, player):
        win_states = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
            (0, 4, 8), (2, 4, 6),             # diagonals
        ]
        for a, b, c in win_states:
            if board[a] == board[b] == board[c] == player:
                return True
        return False

    def is_draw(self, board):
        return EMPTY not in board

    def evaluate(self, board):
        if self.check_winner(board, AI):
            return 1    # AI wins
        elif self.check_winner(board, HUMAN):
            return -1   # Human wins
        else:
            return 0    # Draw / no result yet

    def minimax(self, board, depth, is_maximizing):
        score = self.evaluate(board)
        if score != 0:
            return score
        if self.is_draw(board):
            return 0

        if is_maximizing:
            best_score = -float("inf")
            for i in range(9):
                if board[i] == EMPTY:
                    board[i] = AI
                    value = self.minimax(board, depth + 1, False)
                    board[i] = EMPTY
                    best_score = max(best_score, value)
            return best_score
        else:
            best_score = float("inf")
            for i in range(9):
                if board[i] == EMPTY:
                    board[i] = HUMAN
                    value = self.minimax(board, depth + 1, True)
                    board[i] = EMPTY
                    best_score = min(best_score, value)
            return best_score

    def best_move(self):
        best_score = -float("inf")
        move = None
        for i in range(9):
            if self.board[i] == EMPTY:
                self.board[i] = AI
                score = self.minimax(self.board, 0, False)
                self.board[i] = EMPTY
                if score > best_score:
                    best_score = score
                    move = i
        return move

    def update_game_state(self):
        if self.check_winner(self.board, HUMAN):
            self.game_over = True
            self.status_text = "You win!"
        elif self.check_winner(self.board, AI):
            self.game_over = True
            self.status_text = "AI wins!"
        elif self.is_draw(self.board):
            self.game_over = True
            self.status_text = "It's a draw!"

    # ---------- Drawing ----------

    def draw_board(self):
        self.screen.fill(BG_COLOR)

        # Draw grid lines
        for i in range(1, 3):
            # Vertical lines
            x = BOARD_LEFT + i * CELL_SIZE
            pygame.draw.line(
                self.screen, LINE_COLOR,
                (x, BOARD_TOP),
                (x, BOARD_TOP + BOARD_SIZE),
                4
            )
            # Horizontal lines
            y = BOARD_TOP + i * CELL_SIZE
            pygame.draw.line(
                self.screen, LINE_COLOR,
                (BOARD_LEFT, y),
                (BOARD_LEFT + BOARD_SIZE, y),
                4
            )

        # Draw X and O
        for idx, value in enumerate(self.board):
            if value != EMPTY:
                row = idx // 3
                col = idx % 3
                center_x = BOARD_LEFT + col * CELL_SIZE + CELL_SIZE // 2
                center_y = BOARD_TOP + row * CELL_SIZE + CELL_SIZE // 2
                color = X_COLOR if value == "X" else O_COLOR
                text_surface = self.font.render(value, True, color)
                text_rect = text_surface.get_rect(center=(center_x, center_y))
                self.screen.blit(text_surface, text_rect)

        # Status text
        status_surface = self.small_font.render(self.status_text, True, TEXT_COLOR)
        self.screen.blit(status_surface, (20, 20))

        # Reset button
        pygame.draw.rect(self.screen, BUTTON_COLOR, self.reset_rect, border_radius=8)
        reset_text = self.small_font.render("Reset", True, TEXT_COLOR)
        reset_rect_text = reset_text.get_rect(center=self.reset_rect.center)
        self.screen.blit(reset_text, reset_rect_text)

    # ---------- Event handling ----------

    def handle_mouse_click(self, pos):
        x, y = pos

        # Reset button
        if self.reset_rect.collidepoint(x, y):
            self.reset_game()
            return

        # Ignore clicks if game over
        if self.game_over:
            return

        # Check if click is inside the board area
        if (BOARD_LEFT <= x < BOARD_LEFT + BOARD_SIZE and
                BOARD_TOP <= y < BOARD_TOP + BOARD_SIZE):
            col = (x - BOARD_LEFT) // CELL_SIZE
            row = (y - BOARD_TOP) // CELL_SIZE
            idx = row * 3 + col

            if self.board[idx] == EMPTY:
                # Human move
                self.board[idx] = HUMAN
                self.update_game_state()

                if not self.game_over:
                    # AI move
                    self.status_text = "AI thinking..."
                    self.draw_board()
                    pygame.display.flip()
                    pygame.time.delay(200)  # small delay to visualize thinking

                    move = self.best_move()
                    if move is not None:
                        self.board[move] = AI
                    self.update_game_state()

                    if not self.game_over:
                        self.status_text = "Your turn (X)"

    # ---------- Main loop ----------

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_mouse_click(event.pos)

            self.draw_board()
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = TicTacToePygame()
    game.run()
