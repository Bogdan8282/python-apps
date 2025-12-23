import pygame
import sys

# === Ініціалізація Pygame ===
pygame.init()

# === Константи ===
WIDTH, HEIGHT = 800, 600
FPS = 60
GRAVITY = 0.5

PLAYER_SIZE = 50
PLATFORM_HEIGHT = 80

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (60, 120, 255)

# === Вікно гри ===
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Square Warrior")
clock = pygame.time.Clock()

# === Клас гравця ===
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(midbottom=(WIDTH // 2, HEIGHT - PLATFORM_HEIGHT))
        self.vel_y = 0
        self.on_ground = True

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = -12
            self.on_ground = False

        # Гравітація
        self.vel_y += GRAVITY
        self.rect.y += self.vel_y

        # Межі екрана
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

        # Приземлення на платформу
        if self.rect.bottom >= HEIGHT - PLATFORM_HEIGHT:
            self.rect.bottom = HEIGHT - PLATFORM_HEIGHT
            self.vel_y = 0
            self.on_ground = True

# === Малювання платформи ===
def draw_platform():
    pygame.draw.rect(screen, GREEN, (0, HEIGHT - PLATFORM_HEIGHT, WIDTH, PLATFORM_HEIGHT))

# === Основна функція гри ===
def main():
    player = Player()
    all_sprites = pygame.sprite.Group(player)

    running = True
    while running:
        dt = clock.tick(FPS)

        # Обробка подій
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Оновлення
        all_sprites.update()

        # Малювання
        screen.fill(WHITE)
        draw_platform()
        all_sprites.draw(screen)

        pygame.display.flip()

# === Запуск гри ===
if __name__ == "__main__":
    main()