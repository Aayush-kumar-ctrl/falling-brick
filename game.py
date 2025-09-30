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
WHITE = (255, 255, 255)

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Functions for neon effect
def draw_neon_circle(surface, color, pos, radius):
    for i in range(5, 0, -1):
        alpha = int(50 / i)
        glow = pygame.Surface((radius*4, radius*4), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, alpha), (radius*2, radius*2), radius + i*3)
        surface.blit(glow, (pos[0]-radius*2, pos[1]-radius*2))
    pygame.draw.circle(surface, color, pos, radius)

def draw_neon_rect(surface, color, rect):
    for i in range(5, 0, -1):
        alpha = int(50 / i)
        glow = pygame.Surface((rect.width + i*10, rect.height + i*10), pygame.SRCALPHA)
        pygame.draw.rect(glow, (*color, alpha), glow.get_rect(), border_radius=10)
        surface.blit(glow, (rect.x - i*5, rect.y - i*5))
    pygame.draw.rect(surface, color, rect, border_radius=10)

# Game loop function
def game_loop():
    # Player
    player = pygame.Rect(WIDTH//2 - 25, HEIGHT - 40, 50, 20)
    speed = 7

    # Bombs
    bombs = []
    bomb_speed = 5
    score = 0

    running = True
    while running:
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
                return score  # Game Over
            if bomb.y > HEIGHT:
                bombs.remove(bomb)
                score += 1
                # Increase bomb speed gradually
                if score % 5 == 0:
                    bomb_speed += 0.5

        # Draw everything
        screen.fill(BLACK)
        draw_neon_rect(screen, NEON_BLUE, player)
        for bomb in bombs:
            draw_neon_circle(screen, NEON_BLUE, (bomb.x + bomb.width//2, bomb.y + bomb.height//2), bomb.width//2)

        # Draw score
        text = font.render(f"Score: {score}", True, NEON_BLUE)
        screen.blit(text, (10, 10))

        pygame.display.flip()
        clock.tick(30)

# Main menu / Play Again screen
def main():
    while True:
        score = game_loop()  # Start game
        # Game Over screen
        screen.fill(BLACK)
        over_text = big_font.render("GAME OVER", True, NEON_BLUE)
        score_text = font.render(f"Score: {score}", True, NEON_BLUE)
        retry_text = font.render("Click or Press Any Key to Play Again", True, NEON_BLUE)

        screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 100))
        screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 30))
        screen.blit(retry_text, (WIDTH//2 - retry_text.get_width()//2, HEIGHT//2 + 50))
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type in [pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN]:
                    waiting = False  # restart the game

main()
