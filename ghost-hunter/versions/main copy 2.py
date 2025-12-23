import pygame

clock = pygame.time.Clock()

pygame.init() # З цього моменту починається код гри

screen = pygame.display.set_mode((618, 359)) # flags=pygame.NOFRAME
pygame.display.set_caption("Mushroom Runner")
icon = pygame.image.load('images/icon.png')
pygame.display.set_icon(icon)

bg = pygame.image.load('images/bg.png')
# bg_music = pygame.mixer.Sound('sounds/bg-music.mp3')
# bg_music.play()

player = pygame.image.load('images/player/player-right-stop.png')
walk_right = [
    pygame.image.load('images/player/player-right-stop.png'),
    pygame.image.load('images/player/player-right-move.png'),
    pygame.image.load('images/player/player-right-stop.png'),
    pygame.image.load('images/player/player-right-move2.png')
]
walk_left = [
    pygame.image.load('images/player/player-left-stop.png'),
    pygame.image.load('images/player/player-left-move.png'),
    pygame.image.load('images/player/player-left-stop.png'),
    pygame.image.load('images/player/player-left-move2.png')
]

player_anim_count = 0
bg_x = 0

running = True
while running:
    screen.fill((114, 157, 224))

    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 618, 0))
    screen.blit(walk_right[player_anim_count], (100, 250))
    
    if player_anim_count == 3:
        player_anim_count = 0
    else:
        player_anim_count += 1
    
    bg_x -= 2
    
    if bg_x <= -618:
        bg_x = 0
    
    pygame.display.update()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: # При натисканні ESC
                running=False
    
    clock.tick(20)

pygame.quit()
