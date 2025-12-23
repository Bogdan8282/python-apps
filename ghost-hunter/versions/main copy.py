import pygame

pygame.init() # З цього моменту починається код гри

screen = pygame.display.set_mode((640, 640)) # flags=pygame.NOFRAME
pygame.display.set_caption("My game")
icon = pygame.image.load('images/icon.png')
pygame.display.set_icon(icon)

square = pygame.Surface((50, 150))
square.fill('Blue')

myfont = pygame.font.Font("fonts/Roboto-Medium.ttf", 40)
text_surface = myfont.render("Привіт", True, "Black")

player = pygame.image.load('images/player/player-left-move.png')

running = True
while running:
    screen.fill((114, 157, 224))
    
    screen.blit(square, (0, 0))
    screen.blit(text_surface, (300, 100))
    screen.blit(player, (200, 50))
    pygame.draw.circle(screen, 'Red', (100, 100), 30)
    
    pygame.display.update()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: # При натисканні ESC
                running=False

pygame.quit()
