import pygame
import random

# 🔹 Initialisation
pygame.init()

# Taille de la fenêtre
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Papillon et Cœurs 💖")

# Couleurs
BG_COLOR = (255, 182, 193)       # rose clair
PLAYER_COLOR = (255, 105, 180)   # rose vif pour le papillon
HEART_COLOR = (255, 0, 128)      # rose foncé pour les cœurs
SCORE_COLOR = (199, 21, 133)     # fuchsia pour le score

# Joueur (Papillon) - rectangle simple
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - player_size - 10
player_speed = 7

# Cœur - cercle simple
heart_size = 30
heart_x = random.randint(0, WIDTH - heart_size)
heart_y = -heart_size
heart_speed = 5

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# 🔹 Boucle principale
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)  # 60 FPS
    screen.fill(BG_COLOR)

    # Événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mouvement du joueur
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Déplacement du cœur
    heart_y += heart_speed
    if heart_y > HEIGHT:
        heart_y = -heart_size
        heart_x = random.randint(0, WIDTH - heart_size)

    # Collision
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    heart_rect = pygame.Rect(heart_x, heart_y, heart_size, heart_size)
    if player_rect.colliderect(heart_rect):
        score += 1
        heart_y = -heart_size
        heart_x = random.randint(0, WIDTH - heart_size)

    # Dessin
    pygame.draw.rect(screen, PLAYER_COLOR, player_rect)   # papillon
    pygame.draw.ellipse(screen, HEART_COLOR, heart_rect)  # cœur

    # Score
    score_text = font.render(f"Score: {score}", True, SCORE_COLOR)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()

