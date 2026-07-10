import pygame
import random
import math
from pygame import mixer

#  initialise the pygame
pygame.init()

# create the screen
screen = pygame.display.set_mode((800, 600))

# Title and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load("spaceship.png")
pygame.display.set_icon(icon)

# Background
background = pygame.image.load("space_background.png")

# background sound
mixer.music.load("background.wav")
mixer.music.play(-1)

# player
Player_image = pygame.image.load("spaceship_player.png")
PlayerX = 370
PlayerY = 480
playerX_change = 0

# enemy
enemy_image = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []

no_of_enemies = 6

for i in range(no_of_enemies):
    enemy_image.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 300))
    enemyX_change.append(1)
    enemyY_change.append(30)

# bullet

# ready = You cant see the bullet on the screen
# fire = The bullet is currently moving

bullet_image = pygame.image.load("bullet.png")
bulletX = 0
bulletY = 480
bulletX_change = 0
bulletY_change = 2
bullet_state = "ready"

# score
score_value = 0

font = pygame.font.Font("cambria.ttf", 32)

fontX = 10
fontY = 10

# game over text
over_font = pygame.font.Font("cambria.ttf", 70)


def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255,255,255))
    screen.blit(score, (x, y))


def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over_text, (200, 250))


def player(x, y):
    screen.blit(Player_image, (x, y))


def enemy(x, y, i):
    screen.blit(enemy_image[i], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_image, (x + 16, y + 10))


def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(
        math.pow(enemyX - bulletX, 2) + math.pow(enemyY - bulletY, 2))
    if distance < 27:
        return True
    else:
        return False


# game loop
running = True
while running:

    # RGB - red, green, blue [max value 255]
    screen.fill((0, 0, 0))

    # background
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # if keystroke is pressed check weather it is left or right
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -1

            if event.key == pygame.K_RIGHT:
                playerX_change = 1

            if event.key == pygame.K_SPACE:  # when spacebar is pressed it check weather bullet state is
                if bullet_state == "ready":  # ready or not if it is ready it changes the bullet position
                    bulletX = PlayerX  # and passes it to further code
                fire_bullet(bulletX, bulletY)
                bullet_sound = mixer.Sound("laser.wav")
                bullet_sound.play()

        if event.type == pygame.KEYUP:
            playerX_change = 0

    # to keep player inside screen
    PlayerX += playerX_change

    if PlayerX <= 0:
        PlayerX = 0
    elif PlayerX >= 736:
        PlayerX = 736

    # enemy movement
    for i in range(no_of_enemies):

        # game over
        if enemyY[i] > 440:
            for j in range(no_of_enemies):
                enemyY[j] = 534
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0:
            enemyX_change[i] = 1
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -1
            enemyY[i] += enemyY_change[i]

        # collision
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            bulletY = 480
            bullet_state = "ready"
            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(50, 300)
            score_value += 1
            # no_of_enemies += 1
            explosion_sound = mixer.Sound("explosion.wav")
            explosion_sound.play()

        enemy(enemyX[i], enemyY[i], i)

    if bulletY <= -32:
        bulletY = 480
        bullet_state = "ready"

    # bullet movement
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(PlayerX, PlayerY)
    show_score(fontX, fontY)
    pygame.display.update()
