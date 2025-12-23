import pygame
import random
import sys

# --- Налаштування ---
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 10, 10
MINES_COUNT = 15
CELL_SIZE = WIDTH // COLS

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Сапер")
font = pygame.font.SysFont("arial", 24)

# --- Кольори ---
GRAY = (180, 180, 180)
DARK_GRAY = (100, 100, 100)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)

# --- Клас клітинки ---
class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.is_mine = False
        self.is_open = False
        self.is_flagged = False
        self.neighbor_mines = 0

    def draw(self):
        x = self.col * CELL_SIZE
        y = self.row * CELL_SIZE
        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        if self.is_open:
            pygame.draw.rect(screen, GRAY, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)
            if self.is_mine:
                pygame.draw.circle(screen, RED, rect.center, CELL_SIZE // 4)
            elif self.neighbor_mines > 0:
                text = font.render(str(self.neighbor_mines), True, BLACK)
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)
        else:
            pygame.draw.rect(screen, DARK_GRAY, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)
            if self.is_flagged:
                pygame.draw.circle(screen, RED, rect.center, CELL_SIZE // 4)

# --- Функції ---
def count_neighbor_mines(board):
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c].is_mine:
                continue
            count = 0
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc].is_mine:
                        count += 1
            board[r][c].neighbor_mines = count


def place_mines(board, safe_r, safe_c):
    forbidden = set()

    # Заборона мін у 3x3 зоні першого кліку
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            nr, nc = safe_r + dr, safe_c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                forbidden.add((nr, nc))

    available = [(r, c) for r in range(ROWS) for c in range(COLS)
                 if (r, c) not in forbidden]

    mines = random.sample(available, MINES_COUNT)

    for r, c in mines:
        board[r][c].is_mine = True

    count_neighbor_mines(board)


def open_cell(board, r, c):
    if not (0 <= r < ROWS and 0 <= c < COLS):
        return
    cell = board[r][c]
    if cell.is_open or cell.is_flagged:
        return
    cell.is_open = True
    if cell.neighbor_mines == 0 and not cell.is_mine:
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr != 0 or dc != 0:
                    open_cell(board, r + dr, c + dc)


def check_win(board):
    for row in board:
        for cell in row:
            if not cell.is_mine and not cell.is_open:
                return False
    return True

# --- Головна функція ---
def main():
    board = [[Cell(r, c) for c in range(COLS)] for r in range(ROWS)]
    first_click = True
    game_over = False
    win = False

    while True:
        screen.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if not game_over:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    r, c = y // CELL_SIZE, x // CELL_SIZE
                    cell = board[r][c]

                    if event.button == 1:  # ЛКМ — відкрити клітинку
                        if first_click:
                            place_mines(board, r, c)
                            first_click = False

                        if not cell.is_flagged:
                            if cell.is_mine:
                                cell.is_open = True
                                game_over = True
                            else:
                                open_cell(board, r, c)

                            if check_win(board):
                                game_over = True
                                win = True

                    elif event.button == 3:  # ПКМ — прапорець
                        if not cell.is_open:
                            cell.is_flagged = not cell.is_flagged

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                # R — перезапуск
                board = [[Cell(r, c) for c in range(COLS)] for r in range(ROWS)]
                first_click = True
                game_over = False
                win = False

        # Малювання поля
        for row in board:
            for cell in row:
                cell.draw()

        if game_over:
            text = "Ти переміг!" if win else "Гру закінчено!"
            msg = font.render(f"{text} (Натисни R для рестарту)", True, RED)
            screen.blit(msg, (20, HEIGHT - 40))

        pygame.display.flip()

if __name__ == "__main__":
    main()
