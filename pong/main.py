import pygame
import socket
import threading
import pickle
import sys
import random

# Constants
WIDTH, HEIGHT = 800, 600
PADDLE_WIDTH, PADDLE_HEIGHT = 100, 10
BALL_RADIUS = 7
PADDLE_SPEED = 10
BALL_SPEED = 5
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)

    def move(self, dx):
        self.rect.x += dx
        self.rect.x = max(0, min(WIDTH - PADDLE_WIDTH, self.rect.x))

class Ball:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.dx = BALL_SPEED if random.choice([True, False]) else -BALL_SPEED
        self.dy = BALL_SPEED if random.choice([True, False]) else -BALL_SPEED

    def move(self):
        self.x += self.dx
        self.y += self.dy

    def check_walls(self):
        if self.x <= 0 or self.x >= WIDTH:
            self.dx = -self.dx
        if self.y <= 0:
            return "bottom"  # Очко для гравця знизу
        if self.y >= HEIGHT:
            return "top"  # Очко для гравця зверху
        return None

    def check_paddle(self, paddle):
        if paddle.rect.colliderect(pygame.Rect(self.x - BALL_RADIUS, self.y - BALL_RADIUS, BALL_RADIUS*2, BALL_RADIUS*2)):
            self.dy = -self.dy
            # Змінити напрям м'яча в залежності від розташування ракетки
            hit_pos = (self.x - paddle.rect.x) / PADDLE_WIDTH - 0.5
            self.dx += hit_pos * 2

def draw(screen, top_paddle, bottom_paddle, ball, top_score, bottom_score):
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, top_paddle.rect)
    pygame.draw.rect(screen, WHITE, bottom_paddle.rect)
    pygame.draw.circle(screen, WHITE, (int(ball.x), int(ball.y)), BALL_RADIUS)
    font = pygame.font.Font(None, 36)
    text = font.render(f"Top: {top_score}  Bottom: {bottom_score}", True, WHITE)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - text.get_height()//2))
    pygame.display.flip()

def host_game(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('', port))
    server.listen(1)
    print("Waiting for connection...")
    client, addr = server.accept()
    print(f"Connected to {addr}")

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pong - Host (Bottom Player)")
    clock = pygame.time.Clock()

    top_paddle = Paddle(WIDTH//2 - PADDLE_WIDTH//2, 20)  # Opponent
    bottom_paddle = Paddle(WIDTH//2 - PADDLE_WIDTH//2, HEIGHT - 30)  # Local
    ball = Ball()
    top_score = 0
    bottom_score = 0

    def receive_data():
        while True:
            try:
                data = client.recv(1024)
                if not data:
                    break
                received = pickle.loads(data)
                top_paddle.rect.x = received['paddle_x']
            except:
                break

    threading.Thread(target=receive_data, daemon=True).start()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        dx = 0
        if keys[pygame.K_LEFT]:
            dx -= PADDLE_SPEED
        if keys[pygame.K_RIGHT]:
            dx += PADDLE_SPEED
        bottom_paddle.move(dx)

        # Host handles ball movement
        ball.move()
        score = ball.check_walls()
        if score == "bottom":
            bottom_score += 1
            ball.reset()
        elif score == "top":
            top_score += 1
            ball.reset()
        ball.check_paddle(bottom_paddle)
        ball.check_paddle(top_paddle)

        # Send state to client
        state = {
            'paddle_x': bottom_paddle.rect.x,
            'ball_x': ball.x,
            'ball_y': ball.y,
            'ball_dx': ball.dx,
            'ball_dy': ball.dy,
            'top_score': top_score,
            'bottom_score': bottom_score
        }
        client.send(pickle.dumps(state))

        draw(screen, top_paddle, bottom_paddle, ball, top_score, bottom_score)
        clock.tick(FPS)

    client.close()
    server.close()
    pygame.quit()
    sys.exit()

def client_game(host_ip, port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host_ip, port))
    print("Connected to host")

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pong - Client (Top Player)")
    clock = pygame.time.Clock()

    top_paddle = Paddle(WIDTH//2 - PADDLE_WIDTH//2, 20)  # Local
    bottom_paddle = Paddle(WIDTH//2 - PADDLE_WIDTH//2, HEIGHT - 30)  # Opponent
    ball = Ball()  # Dummy, will be updated from host
    top_score = 0
    bottom_score = 0

    def send_data():
        while True:
            try:
                data = {'paddle_x': top_paddle.rect.x}
                client.send(pickle.dumps(data))
                pygame.time.wait(10)  # Send every 10ms
            except:
                break

    threading.Thread(target=send_data, daemon=True).start()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        dx = 0
        if keys[pygame.K_LEFT]:
            dx -= PADDLE_SPEED
        if keys[pygame.K_RIGHT]:
            dx += PADDLE_SPEED
        top_paddle.move(dx)

        # Receive state from host
        try:
            data = client.recv(1024)
            if not data:
                break
            state = pickle.loads(data)
            bottom_paddle.rect.x = state['paddle_x']
            ball.x = state['ball_x']
            ball.y = state['ball_y']
            ball.dx = state['ball_dx']
            ball.dy = state['ball_dy']
            top_score = state['top_score']
            bottom_score = state['bottom_score']
        except:
            break

        # Client does not handle collisions, only draws

        draw(screen, top_paddle, bottom_paddle, ball, top_score, bottom_score)
        clock.tick(FPS)

    client.close()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    choice = input("Are you the host (h) or client (c)? ")
    if choice.lower() == 'h':
        port = int(input("Enter port: "))
        host_game(port)
    elif choice.lower() == 'c':
        host_ip = input("Enter host IP: ")
        port = int(input("Enter port: "))
        client_game(host_ip, port)
    else:
        print("Invalid choice")