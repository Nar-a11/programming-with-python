import pygame
import time
import random

pygame.font.init()

# Window setup
WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodge")

# Load background
BG = pygame.transform.scale(pygame.image.load("space_c.jpg"), (WIDTH, HEIGHT))

# Jet setup
JET_WIDTH, JET_HEIGHT = 60, 60
JET_IMG = pygame.image.load("Jet12.jpg")
JET_IMG = pygame.transform.scale(JET_IMG, (JET_WIDTH, JET_HEIGHT))

# Game constants
PLAYER_VEL = 5
STAR_WIDTH = 10
STAR_HEIGHT = 20
STAR_VEL = 3

FONT = pygame.font.SysFont("comicsans", 30)

def draw(player_x, player_y, elapsed_time, stars):
    WIN.blit(BG, (0, 0))

    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white")
    WIN.blit(time_text, (10, 10))

    WIN.blit(JET_IMG, (player_x, player_y))

    for star in stars:
        pygame.draw.rect(WIN, "yellow", star)

    pygame.display.update()

def main():
    run = True
    clock = pygame.time.Clock()

    player_x = 200
    player_y = HEIGHT - JET_HEIGHT

    start_time = time.time()
    elapsed_time = 0

    star_add_increment = 2000
    star_count = 0

    stars = []
    hit = False

    while run:
        star_count += clock.tick(60)
        elapsed_time = time.time() - start_time

        # Add stars periodically
        if star_count >= star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
                stars.append(star)

            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x - PLAYER_VEL >= 0:
            player_x -= PLAYER_VEL
        if keys[pygame.K_RIGHT] and player_x + PLAYER_VEL + JET_WIDTH <= WIDTH:
            player_x += PLAYER_VEL

        # Collision detection
        player_rect = pygame.Rect(player_x, player_y, JET_WIDTH, JET_HEIGHT)
        for star in stars[:]:
            star.y += STAR_VEL
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.colliderect(player_rect):
                stars.remove(star)
                hit = True
                break

        if hit:
            lost_text = FONT.render("You Lost!", 1, "white")
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000)
            break

        draw(player_x, player_y, elapsed_time, stars)

    pygame.quit()

if __name__ == "__main__":
    main()