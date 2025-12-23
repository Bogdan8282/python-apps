import pygame
import random
import sys

pygame.init()

# === Константи ===
WIDTH, HEIGHT = 800, 600
FPS = 60
GRAVITY = 0.5

PLAYER_SIZE = 50
ENEMY_SIZE = 50
PLATFORM_HEIGHT = 80

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 60, 60)
BLUE = (60, 120, 255)

# === Ініціалізація ===
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Платформер")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 36)

# === Класи ===
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(midbottom=(WIDTH//2, HEIGHT-PLATFORM_HEIGHT))
        self.vel_y = 0
        self.on_ground = True
        self.score = 0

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

        # Приземлення
        if self.rect.bottom >= HEIGHT - PLATFORM_HEIGHT:
            self.rect.bottom = HEIGHT - PLATFORM_HEIGHT
            self.vel_y = 0
            self.on_ground = True


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((ENEMY_SIZE, ENEMY_SIZE))
        self.image.fill(RED)
        self.rect = self.image.get_rect(midtop=(random.randint(ENEMY_SIZE, WIDTH - ENEMY_SIZE), 0))
        self.vel_y = random.uniform(2, 4)
        self.vel_x = random.choice([-2, 2])
        self.on_ground = False

    def update(self):
        if not self.on_ground:
            self.rect.y += self.vel_y
            self.vel_y += GRAVITY
            if self.rect.bottom >= HEIGHT - PLATFORM_HEIGHT:
                self.rect.bottom = HEIGHT - PLATFORM_HEIGHT
                self.vel_y = 0
                self.on_ground = True
        else:
            self.rect.x += self.vel_x
            if self.rect.left <= 0 or self.rect.right >= WIDTH:
                self.vel_x *= -1

        if self.rect.top > HEIGHT:
            self.kill()


# === Допоміжні функції ===
def draw_platform():
    pygame.draw.rect(screen, GREEN, (0, HEIGHT - PLATFORM_HEIGHT, WIDTH, PLATFORM_HEIGHT))

def show_game_over(score):
    screen.fill(BLACK)
    text1 = font.render(f"Ти програв! Очки: {score}", True, WHITE)
    text2 = font.render("Натисни [R], щоб почати заново,", True, WHITE)
    text3 = font.render("або [ESC], щоб вийти", True, WHITE)
    screen.blit(text1, (WIDTH//2 - text1.get_width()//2, HEIGHT//3))
    screen.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2-15))
    screen.blit(text3, (WIDTH//2 - text3.get_width()//2, HEIGHT//2+25))
    pygame.display.flip()

# === Основна гра ===
def main():
    player = Player()
    enemies = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group(player)

    enemy_timer = 0
    enemy_spawn_rate = 2000
    difficulty_timer = 0

    running = True
    while running:
        dt = clock.tick(FPS)
        enemy_timer += dt
        difficulty_timer += dt

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Збільшення складності
        if difficulty_timer > 10000 and enemy_spawn_rate > 500:
            enemy_spawn_rate -= 100
            difficulty_timer = 0

        # Спавн ворогів
        if enemy_timer > enemy_spawn_rate:
            enemy_timer = 0
            enemy = Enemy()
            enemies.add(enemy)
            all_sprites.add(enemy)

        # Оновлення
        all_sprites.update()

        # Колізії
        for enemy in enemies:
            if player.rect.colliderect(enemy.rect) and player.vel_y > 0 and player.rect.bottom - enemy.rect.top < 20:
                enemy.kill()
                player.vel_y = -10
                player.score += 1
            elif player.rect.colliderect(enemy.rect):
                game_over(player.score)
                return

        # Малювання
        screen.fill(WHITE)
        draw_platform()
        all_sprites.draw(screen)

        score_text = font.render(f"Очки: {player.score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()


def game_over(score):
    while True:
        show_game_over(score)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                    return
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


if __name__ == "__main__":
    main()
