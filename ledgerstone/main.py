"""
Flappy Bird — click anywhere to flap and fly!
Run with: python flappy_bird.py
Requires: pip install pygame
"""
import pygame
import random
import sys

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
pygame.init()

WIDTH, HEIGHT = 420, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
FPS = 60

# Colors
SKY_BLUE = (78, 192, 202)
GROUND_GREEN = (222, 216, 149)
PIPE_GREEN = (76, 175, 80)
PIPE_DARK = (56, 142, 60)
BIRD_YELLOW = (255, 204, 0)
BIRD_ORANGE = (255, 140, 0)
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)

font_big = pygame.font.SysFont("arial", 48, bold=True)
font_med = pygame.font.SysFont("arial", 28, bold=True)
font_small = pygame.font.SysFont("arial", 20)

# ---------------------------------------------------------------------------
# Bird
# ---------------------------------------------------------------------------
class Bird:
    def __init__(self):
        self.x = 90
        self.y = HEIGHT // 2
        self.radius = 16
        self.velocity = 0
        self.gravity = 0.5
        self.flap_strength = -8.5
        self.rotation = 0

    def flap(self):
        self.velocity = self.flap_strength

    def update(self):
        self.velocity += self.gravity
        self.y += self.velocity
        # rotate bird based on velocity (nose up when flapping, down when falling)
        self.rotation = max(-30, min(90, self.velocity * 4))

    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius, self.y - self.radius,
            self.radius * 2, self.radius * 2
        )

    def draw(self, surface):
        # body
        body = pygame.Surface((self.radius * 2 + 6, self.radius * 2 + 6), pygame.SRCALPHA)
        pygame.draw.circle(body, BIRD_YELLOW, (self.radius + 3, self.radius + 3), self.radius)
        pygame.draw.circle(body, BIRD_ORANGE, (self.radius + 3, self.radius + 3), self.radius, 3)
        # eye
        pygame.draw.circle(body, WHITE, (self.radius + 10, self.radius - 2), 5)
        pygame.draw.circle(body, BLACK, (self.radius + 12, self.radius - 2), 2)
        # beak
        pygame.draw.polygon(body, (255, 100, 0), [
            (self.radius * 2 - 2, self.radius + 2),
            (self.radius * 2 + 6, self.radius + 5),
            (self.radius * 2 - 2, self.radius + 9),
        ])
        rotated = pygame.transform.rotate(body, -self.rotation)
        rect = rotated.get_rect(center=(self.x, self.y))
        surface.blit(rotated, rect)


# ---------------------------------------------------------------------------
# Pipes
# ---------------------------------------------------------------------------
class PipePair:
    GAP = 165
    WIDTH = 62
    SPEED = 3

    def __init__(self, x):
        self.x = x
        self.top_height = random.randint(80, HEIGHT - 220)
        self.scored = False

    def update(self):
        self.x -= self.SPEED

    def off_screen(self):
        return self.x < -self.WIDTH

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, self.WIDTH, self.top_height)
        bottom_rect = pygame.Rect(
            self.x, self.top_height + self.GAP, self.WIDTH,
            HEIGHT - (self.top_height + self.GAP)
        )
        return top_rect, bottom_rect

    def draw(self, surface):
        top_rect, bottom_rect = self.get_rects()
        for rect in (top_rect, bottom_rect):
            pygame.draw.rect(surface, PIPE_GREEN, rect)
            pygame.draw.rect(surface, PIPE_DARK, rect, 4)
        # pipe caps for a nicer look
        pygame.draw.rect(surface, PIPE_DARK, (self.x - 4, self.top_height - 24, self.WIDTH + 8, 24))
        pygame.draw.rect(surface, PIPE_DARK, (self.x - 4, self.top_height + self.GAP, self.WIDTH + 8, 24))


# ---------------------------------------------------------------------------
# Game state
# ---------------------------------------------------------------------------
def new_game():
    return Bird(), [], 0, False


bird, pipes, score, game_over = new_game()
GROUND_HEIGHT = 60
pipe_timer = 0
PIPE_INTERVAL = 90  # frames between new pipes
high_score = 0

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type in (pygame.MOUSEBUTTONDOWN,):
            if game_over:
                bird, pipes, score, game_over = new_game()
                pipe_timer = 0
            else:
                bird.flap()
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_over:
                bird, pipes, score, game_over = new_game()
                pipe_timer = 0
            else:
                bird.flap()

    if not game_over:
        bird.update()

        pipe_timer += 1
        if pipe_timer >= PIPE_INTERVAL:
            pipes.append(PipePair(WIDTH + 20))
            pipe_timer = 0

        for pipe in pipes:
            pipe.update()
        pipes = [p for p in pipes if not p.off_screen()]

        bird_rect = bird.get_rect()

        # collisions with ground / ceiling
        if bird.y + bird.radius >= HEIGHT - GROUND_HEIGHT or bird.y - bird.radius <= 0:
            game_over = True

        # collisions with pipes + scoring
        for pipe in pipes:
            top_rect, bottom_rect = pipe.get_rects()
            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                game_over = True
            if not pipe.scored and pipe.x + pipe.WIDTH < bird.x:
                pipe.scored = True
                score += 1

        if game_over:
            high_score = max(high_score, score)

    # -------------------- draw --------------------
    screen.fill(SKY_BLUE)

    for pipe in pipes:
        pipe.draw(screen)

    # ground
    pygame.draw.rect(screen, GROUND_GREEN, (0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT))
    pygame.draw.rect(screen, (180, 170, 110), (0, HEIGHT - GROUND_HEIGHT, WIDTH, 6))

    bird.draw(screen)

    # score
    score_surf = font_big.render(str(score), True, WHITE)
    outline = font_big.render(str(score), True, BLACK)
    for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
        screen.blit(outline, (WIDTH // 2 - outline.get_width() // 2 + dx, 30 + dy))
    screen.blit(score_surf, (WIDTH // 2 - score_surf.get_width() // 2, 30))

    if not pipes and not game_over and score == 0:
        hint = font_small.render("Click anywhere to flap!", True, BLACK)
        screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 - 60))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))

        title = font_big.render("Game Over", True, WHITE)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 90))

        final_score = font_med.render(f"Score: {score}", True, WHITE)
        screen.blit(final_score, (WIDTH // 2 - final_score.get_width() // 2, HEIGHT // 2 - 30))

        best = font_med.render(f"Best: {high_score}", True, WHITE)
        screen.blit(best, (WIDTH // 2 - best.get_width() // 2, HEIGHT // 2 + 10))

        restart = font_small.render("Click or press SPACE to play again", True, WHITE)
        screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, HEIGHT // 2 + 60))

    pygame.display.flip()

pygame.quit()
sys.exit()