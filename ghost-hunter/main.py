import pygame
import random

clock = pygame.time.Clock()

pygame.init()

# ------------- НАЛАШТУВАННЯ -------------

# Сцена

screen = pygame.display.set_mode((618, 359)) # flags=pygame.NOFRAME
pygame.display.set_caption("Ghost Hunter")
icon = pygame.image.load('images/icon.png').convert_alpha()
pygame.display.set_icon(icon)

big_text = pygame.font.Font("fonts/Roboto-Medium.ttf", 40)
medium_text = pygame.font.Font("fonts/Roboto-Medium.ttf", 30)
small_text = pygame.font.Font("fonts/Roboto-Medium.ttf", 18)

bg = pygame.image.load('images/bg.png').convert()

# Завантаження музики
# pygame.mixer.music.load("sounds/bg-music.mp3")
# pygame.mixer.music.set_volume(0.02)  # Регулювання гучності
# pygame.mixer.music.play(-1) # Нескінченна музика

# Гравець

walk_right = [
    pygame.image.load('images/player/player-right-stop.png').convert_alpha(),
    pygame.image.load('images/player/player-right-move.png').convert_alpha(),
    pygame.image.load('images/player/player-right-stop.png').convert_alpha(),
    pygame.image.load('images/player/player-right-move2.png').convert_alpha()
]
walk_left = [
    pygame.image.load('images/player/player-left-stop.png').convert_alpha(),
    pygame.image.load('images/player/player-left-move.png').convert_alpha(),
    pygame.image.load('images/player/player-left-stop.png').convert_alpha(),
    pygame.image.load('images/player/player-left-move2.png').convert_alpha()
]

player_anim_count = 0
bg_x = 0

player_speed = 6
player_x = 150
player_y = 250

is_jump = False
jump_count = 8

# Механіки
game_lost = False
lose_label = big_text.render("Game Lost", True, "Black")
restart_label = medium_text.render("Restart", True, "Black")
restart_label_rect = restart_label.get_rect(topleft=(255, 170))


bullets_left = 5
bullet = pygame.image.load('images/bullet.png').convert_alpha()
bullets = []

xp = 0

random.seed(52)

# Вороги
ghost = pygame.image.load('images/ghost.png').convert_alpha()
ghost_list_in_game = []

ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 3200)

# ------------- ГОЛОВНИЙ ЦИКЛ -------------

running = True
while running:
    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 618, 0))
    
    if not game_lost:
        player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))
        
        if ghost_list_in_game:
            for (i, el) in enumerate(ghost_list_in_game):
                el.x -= 10
                screen.blit(ghost, el)
                
                if el.x < -10:
                    ghost_list_in_game.pop(i)
                    xp += 1
        
                if player_rect.colliderect(el):
                    game_lost = True
        
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            screen.blit(walk_left[player_anim_count], (player_x, player_y))
        else:
            screen.blit(walk_right[player_anim_count], (player_x, player_y))
        
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 50:
            player_x -= player_speed
        elif (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_x < 220:
            player_x += player_speed
        
        if not is_jump:
            if keys[pygame.K_SPACE] or keys[pygame.K_w]:
                is_jump = True
        else:
            if jump_count >= -8:
                if jump_count > 0:
                    player_y -= (jump_count ** 2) / 2
                else:
                    player_y += (jump_count ** 2) / 2
                jump_count -= 1
            else:
                is_jump = False
                jump_count = 8
        
        if player_anim_count == 3:
            player_anim_count = 0
        else:
            player_anim_count += 1
        
        bg_x -= player_speed
        
        if bg_x <= -618:
            bg_x = 0
        
        if bullets:
            for (i, el) in enumerate(bullets):
                screen.blit(bullet, (el.x, el.y))
                el.x += 7
                
                if el.x > 630:
                    bullets.pop(i)
                    
                if ghost_list_in_game:
                    for (index, ghost_el) in enumerate(ghost_list_in_game):
                        if el.colliderect(ghost_el):
                            ghost_list_in_game.pop(index)
                            bullets.pop(i)
                            xp += 1
        
        if xp == 3:
            pygame.time.set_timer(ghost_timer, random.randint(2500, 3000))
            
        if xp == 6:
            pygame.time.set_timer(ghost_timer, random.randint(2000, 2500))
        
        clock.tick(10)
    else:
        screen.fill((114, 157, 224))
        screen.blit(lose_label, (210, 90))
        screen.blit(restart_label, (255, 170))
    
        mouse = pygame.mouse.get_pos()
        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            game_lost = False
            player_x = 150
            ghost_list_in_game.clear()
            bullets.clear()
            bullets_left = 5
            xp = 0
            pygame.time.set_timer(ghost_timer, 3200)
    
    xp_label = small_text.render(f"XP: {xp}", True, (255, 255, 255))
    screen.blit(xp_label, (15, 15))
    
    pygame.display.update()
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
            pygame.quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running=False
                pygame.quit()
        if event.type == ghost_timer:
            if xp > 5:
                ghost_list_in_game.append(ghost.get_rect(topleft=(620, random.choice([250, 220, 160]))))
            elif xp > 3:
                ghost_list_in_game.append(ghost.get_rect(topleft=(620, random.choice([250, 160]))))
            else:
                ghost_list_in_game.append(ghost.get_rect(topleft=(620, 250)))
        if running and event.type == pygame.KEYUP and event.key == pygame.K_f and bullets_left > 0:
            bullets.append(bullet.get_rect(topleft=(player_x + 30, player_y + 10)))
            bullets_left -= 1