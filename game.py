import pygame, random, sys

pygame.init()
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
WHITE, RED, BLUE = (255,255,255), (200,0,0), (0,0,200)

# Player
player = pygame.Rect(WIDTH//2 - 25, HEIGHT - 40, 50, 20)
speed = 7

# Bricks
bricks = []
brick_speed = 5
score = 0
font = pygame.font.SysFont(None, 40)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    # Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += speed

    # Spawn bricks
    if random.randint(1, 30) == 1:  # random chance
        bricks.append(pygame.Rect(random.randint(0, WIDTH-30), 0, 30, 30))

    # Move bricks
    for brick in bricks[:]:
        brick.y += brick_speed
        if brick.colliderect(player):
            print("Game Over! Score:", score)
            pygame.quit(); sys.exit()
        if brick.y > HEIGHT:
            bricks.remove(brick)
            score += 1

    # Draw
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    for brick in bricks:
        pygame.draw.rect(screen, RED, brick)

    text = font.render(f"Score: {score}", True, (0,0,0))
    screen.blit(text, (10,10))

    pygame.display.flip()
    clock.tick(30)
