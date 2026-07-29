import pygame
import random
import sys
import os

# Initialize pygame
pygame.init()

# -----------------------------
# Screen setup
# -----------------------------

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption("Temple Run")


# -----------------------------
# Colors
# -----------------------------

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)


# -----------------------------
# Image paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE_DIR, "assets")


road_path = os.path.join(ASSETS, "road.jpg")
player_path = os.path.join(ASSETS, "player.jpg")
enemy_path = os.path.join(ASSETS, "enemy.png")
gorilla_path = os.path.join(ASSETS, "gorilla.jpg")


# Check files exist

required_files = [
    road_path,
    player_path,
    enemy_path,
    gorilla_path
]


for file in required_files:

    if not os.path.exists(file):

        print("Missing image:", file)
        pygame.quit()
        sys.exit()


# -----------------------------
# Load images
# -----------------------------

# Background (JPEG)
road_image = pygame.image.load(
    road_path
).convert()

road_image = pygame.transform.scale(
    road_image,
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)


# Player (JPG)
player_image = pygame.image.load(
    player_path
).convert()

player_image = pygame.transform.scale(
    player_image,
    (50, 100)
)


# Enemy (PNG)
enemy_image = pygame.image.load(
    enemy_path
).convert_alpha()

enemy_image = pygame.transform.scale(
    enemy_image,
    (50, 100)
)


# Gorilla (JPG)
gorilla_image = pygame.image.load(
    gorilla_path
).convert()

gorilla_image = pygame.transform.scale(
    gorilla_image,
    (60, 120)
)



# -----------------------------
# Game variables
# -----------------------------

player_pos = [
    SCREEN_WIDTH // 2,
    SCREEN_HEIGHT - 150
]


enemy_list = []
gorilla_list = []


speed = 5
score = 0


font = pygame.font.SysFont(
    "monospace",
    35
)



# -----------------------------
# Functions
# -----------------------------


def spawn_objects():

    if len(enemy_list) + len(gorilla_list) < 7:

        x = random.randint(
            0,
            SCREEN_WIDTH - 60
        )


        if random.random() < 0.7:

            enemy_list.append(
                [x, 0]
            )

        else:

            gorilla_list.append(
                [x, 0]
            )



def move_objects():

    global score


    for enemy in enemy_list[:]:

        enemy[1] += speed


        if enemy[1] > SCREEN_HEIGHT:

            enemy_list.remove(enemy)

            score += 5



    for gorilla in gorilla_list[:]:

        gorilla[1] += speed


        if gorilla[1] > SCREEN_HEIGHT:

            gorilla_list.remove(gorilla)




def draw_objects():

    for enemy in enemy_list:

        screen.blit(
            enemy_image,
            enemy
        )


    for gorilla in gorilla_list:

        screen.blit(
            gorilla_image,
            gorilla
        )




def collision(player, obj, size):

    px, py = player

    ox, oy = obj

    ow, oh = size


    return (
        px < ox + ow and
        px + 50 > ox and
        py < oy + oh and
        py + 100 > oy
    )




def check_collision():

    for enemy in enemy_list[:]:

        if collision(
            player_pos,
            enemy,
            (50,100)
        ):

            enemy_list.remove(enemy)

            return "enemy"



    for gorilla in gorilla_list[:]:

        if collision(
            player_pos,
            gorilla,
            (60,120)
        ):

            return "gorilla"



    return None




def start_screen():

    screen.fill(BLACK)


    title = font.render(
        "Temple Run",
        True,
        GREEN
    )


    start = font.render(
        "Press S to Start",
        True,
        WHITE
    )


    screen.blit(
        title,
        (270,200)
    )


    screen.blit(
        start,
        (250,300)
    )


    pygame.display.update()



    while True:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                sys.exit()


            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_s:

                    return




def game_over_screen():

    screen.fill(BLACK)


    text = font.render(
        "GAME OVER",
        True,
        RED
    )


    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )


    screen.blit(
        text,
        (260,200)
    )


    screen.blit(
        score_text,
        (300,300)
    )


    pygame.display.update()


    pygame.time.wait(3000)




def game_loop():

    global score


    score = 0

    player_pos[0] = SCREEN_WIDTH // 2


    clock = pygame.time.Clock()


    running = True


    while running:


        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()

                sys.exit()



        keys = pygame.key.get_pressed()


        if keys[pygame.K_LEFT]:

            player_pos[0] -= 10


        if keys[pygame.K_RIGHT]:

            player_pos[0] += 10



        if player_pos[0] < 0:

            player_pos[0] = 0


        if player_pos[0] > SCREEN_WIDTH - 50:

            player_pos[0] = SCREEN_WIDTH - 50



        screen.blit(
            road_image,
            (0,0)
        )


        spawn_objects()

        move_objects()

        draw_objects()


        screen.blit(
            player_image,
            player_pos
        )



        result = check_collision()


        if result == "enemy":

            score += 5


        elif result == "gorilla":

            running = False




        score_display = font.render(
            f"Score: {score}",
            True,
            WHITE
        )


        screen.blit(
            score_display,
            (10,10)
        )


        pygame.display.update()


        clock.tick(30)



    game_over_screen()




# -----------------------------
# Main
# -----------------------------

if __name__ == "__main__":

    while True:

        start_screen()

        game_loop()