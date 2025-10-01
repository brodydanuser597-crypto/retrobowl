import pygame
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FIELD_COLOR = (0, 128, 0)
LINE_COLOR = (255, 255, 255)
PLAYER_COLOR_A = (255, 0, 0)
PLAYER_COLOR_B = (0, 0, 255)
BALL_COLOR = (255, 255, 0)
FONT_COLOR = (255, 255, 255)

# Player settings
PLAYER_WIDTH, PLAYER_HEIGHT = 15, 30
BALL_SIZE = 10

# Create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('80s Style Football Game')

# Create a font
font = pygame.font.Font(None, 36)

# Player class
class Player:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.color = color

    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

# AI for the opposing team
class AIPlayer:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.color = color

    def move_towards_ball(self, ball):
        if self.rect.x < ball.rect.x:
            self.rect.x += 2
        else:
            self.rect.x -= 2

# Ball class
class Ball:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_SIZE, BALL_SIZE)
        self.color = BALL_COLOR

# Initialize players and ball
player_a = Player(100, HEIGHT // 2, PLAYER_COLOR_A)
player_b = AIPlayer(700, HEIGHT // 2, PLAYER_COLOR_B)
ball = Ball()

# Score tracking
score_a = 0
score_b = 0

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_a.move(0, -5)
    if keys[pygame.K_DOWN]:
        player_a.move(0, 5)
    if keys[pygame.K_LEFT]:
        player_a.move(-5, 0)
    if keys[pygame.K_RIGHT]:
        player_a.move(5, 0)

    # AI movement
    player_b.move_towards_ball(ball)

    # Clear the screen
    screen.fill(FIELD_COLOR)

    # Draw field lines
    for i in range(0, HEIGHT, 50):
        pygame.draw.line(screen, LINE_COLOR, (0, i), (WIDTH, i), 2)
    for i in range(0, WIDTH, 100):
        pygame.draw.line(screen, LINE_COLOR, (i, 0), (i, HEIGHT), 2)

    # Draw players and ball
    pygame.draw.rect(screen, player_a.color, player_a.rect)
    pygame.draw.rect(screen, player_b.color, player_b.rect)
    pygame.draw.ellipse(screen, ball.color, ball.rect)

    # Draw the score
    score_text = font.render(f'Score: A {score_a} - B {score_b}', True, FONT_COLOR)
    screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 10))

    # Update the display
    pygame.display.flip()
    pygame.time.delay(30)

pygame.quit()