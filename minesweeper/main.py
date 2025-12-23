import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 10, 10
CELL_SIZE = WIDTH // COLS

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Сапер")

# Кольори
GRAY = (180, 180, 180)
DARK_GRAY = (100, 100, 100)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Клас клітинки
class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.is_open = False

    def draw(self):
        x = self.col * CELL_SIZE
        y = self.row * CELL_SIZE
        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        if not self.is_open:
            pygame.draw.rect(screen, DARK_GRAY, rect)
        else:
            pygame.draw.rect(screen, GRAY, rect)

        pygame.draw.rect(screen, BLACK, rect, 2)

# Створюємо поле
board = [[Cell(r, c) for c in range(COLS)] for r in range(ROWS)]

# Основний цикл гри
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for row in board:
        for cell in row:
            cell.draw()

    pygame.display.flip()

pygame.quit()
sys.exit()
