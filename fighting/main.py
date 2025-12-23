import pygame
import sys
import math

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
RED = (255, 60, 60)
BLUE = (60, 60, 255)

PLAYER_RADIUS = 25
PLAYER_SPEED = 6
SWORD_LENGTH = 60
SWORD_WIDTH = 10
ROT_SPEED = 0.15

p1_x, p1_y = 150, HEIGHT // 2
p2_x, p2_y = 650, HEIGHT // 2

p1_angle = 0
p2_angle = math.pi # pi = 180 градусів

score1 = 0
score2 = 0

font = pygame.font.SysFont(None, 36)

# === Поверхня меча ===
def create_sword():
    surf = pygame.Surface((SWORD_LENGTH, SWORD_WIDTH), pygame.SRCALPHA)
    pygame.draw.rect(surf, WHITE, (0, 0, SWORD_LENGTH, SWORD_WIDTH))
    return surf

sword_surf = create_sword()

# === Маска кола ===
circle_surf = pygame.Surface((PLAYER_RADIUS * 2, PLAYER_RADIUS * 2), pygame.SRCALPHA)
pygame.draw.circle(circle_surf, (255, 255, 255),
                   (PLAYER_RADIUS, PLAYER_RADIUS), PLAYER_RADIUS)
circle_mask = pygame.mask.from_surface(circle_surf)

while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    # === Рух ===
    if keys[pygame.K_w]: p1_y -= PLAYER_SPEED
    if keys[pygame.K_s]: p1_y += PLAYER_SPEED
    if keys[pygame.K_a]: p1_x -= PLAYER_SPEED
    if keys[pygame.K_d]: p1_x += PLAYER_SPEED

    if keys[pygame.K_i]: p2_y -= PLAYER_SPEED
    if keys[pygame.K_k]: p2_y += PLAYER_SPEED
    if keys[pygame.K_j]: p2_x -= PLAYER_SPEED
    if keys[pygame.K_l]: p2_x += PLAYER_SPEED

    # === Обертання мечів ===
    if keys[pygame.K_x]:
        p1_angle += ROT_SPEED
    if keys[pygame.K_m]:
        p2_angle -= ROT_SPEED

    # === Функція обчислення меча ===
    def get_sword(player_x, player_y, angle):
        offset_x = math.cos(angle) * (PLAYER_RADIUS + SWORD_LENGTH // 2)
        offset_y = math.sin(angle) * (PLAYER_RADIUS + SWORD_LENGTH // 2)

        rotated = pygame.transform.rotate(
            sword_surf, -math.degrees(angle)
        )

        rect = rotated.get_rect(
            center=(player_x + offset_x, player_y + offset_y)
        )

        mask = pygame.mask.from_surface(rotated)
        return rotated, rect, mask

    sword1, sword1_rect, sword1_mask = get_sword(p1_x, p1_y, p1_angle)
    sword2, sword2_rect, sword2_mask = get_sword(p2_x, p2_y, p2_angle)

    # === Колізії ===
    p2_rect = pygame.Rect(
        p2_x - PLAYER_RADIUS, p2_y - PLAYER_RADIUS,
        PLAYER_RADIUS * 2, PLAYER_RADIUS * 2
    )

    p1_rect = pygame.Rect(
        p1_x - PLAYER_RADIUS, p1_y - PLAYER_RADIUS,
        PLAYER_RADIUS * 2, PLAYER_RADIUS * 2
    )

    offset_1 = (p2_rect.x - sword1_rect.x, p2_rect.y - sword1_rect.y)
    offset_2 = (p1_rect.x - sword2_rect.x, p1_rect.y - sword2_rect.y)

    if sword1_mask.overlap(circle_mask, offset_1):
        score1 += 1
        p1_x, p1_y = 150, HEIGHT // 2
        p2_x, p2_y = 650, HEIGHT // 2

    if sword2_mask.overlap(circle_mask, offset_2):
        score2 += 1
        p1_x, p1_y = 150, HEIGHT // 2
        p2_x, p2_y = 650, HEIGHT // 2

    # === Малювання ===
    screen.fill((30, 30, 30))

    pygame.draw.circle(screen, BLUE, (int(p1_x), int(p1_y)), PLAYER_RADIUS)
    pygame.draw.circle(screen, RED, (int(p2_x), int(p2_y)), PLAYER_RADIUS)

    screen.blit(sword1, sword1_rect)
    screen.blit(sword2, sword2_rect)

    text = font.render(f"P1: {score1}    P2: {score2}", True, WHITE)
    screen.blit(text, (WIDTH // 2 - 100, 20))

    pygame.display.flip()
