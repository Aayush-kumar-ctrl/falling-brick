import pygame, random, sys

# Initialize
pygame.init()
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Falling Bombs")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
NEON_BLUE = (0, 255, 255)

# Player
player = pygame.Rect(WIDTH//2 - 25, HEIGHT - 40, 50, 20)
speed = 7

# Bombs
bombs = []
bomb_speed = 5
score = 0
font = pygame.font.SysFont(None, 40)

def draw_neon_circle(surface, color, pos, radius):
    """Draw a neon glow effect"""
    for i in range(5, 0, -1):
        alpha = int(50 / i)
        glow = pygame.Surface((radius*4, radius*4), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, alpha), (radius*2, radius*2), radius + i*3)
        surface.blit(glow, (pos[0]-radius*2, pos[1]-radius*2))
    pygame.draw.circle(surface, color, pos, radius)  # main circle

def draw_neon_rect(surface, color, rect):
    """Draw neon glow for rectangle"""
    for i in range(5, 0, -1):
        alpha = int(50 / i)
        glow = pygame.Surface((rect.width + i*10, rect.height + i*10), pygame.SRCALPHA)
        pygame.draw.rect(glow, (*color, alpha), glow.get_rect(), border_radius=10)
        surface.blit(glow, (rect.x - i*5, rect.y - i*5))
    pygame.draw.rect(surface, color, rect, border_radius=10)  # main rect

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.pos[0] < WIDTH // 2 and player.left > 0:
                player.x -= speed * 2
            elif event.pos[0] > WIDTH // 2 and player.right < WIDTH:
                player.x += speed * 2

    # Keyboard input
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += speed

    # Spawn bombs
    if random.randint(1, 30) == 1:
        bombs.append(pygame.Rect(random.randint(0, WIDTH-30), 0, 30, 30))

    # Move bombs
    for bomb in bombs[:]:
        bomb.y += bomb_speed
        if bomb.colliderect(player):
            print("Game Over! Score:", score)
            pygame.quit(); sys.exit()
        if bomb.y > HEIGHT:
            bombs.remove(bomb)
            score += 1

    # Draw background
    screen.fill(BLACK)

    # Draw player paddle with neon
    draw_neon_rect(screen, NEON_BLUE, player)

    # Draw bombs with neon
    for bomb in bombs:
        draw_neon_circle(screen, NEON_BLUE, (bomb.x + bomb.width//2, bomb.y + bomb.height//2), bomb.width//2)

    # Draw score
    text = font.render(f"Score: {score}", True, NEON_BLUE)
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(30)
