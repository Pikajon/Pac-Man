import pygame
from player import Player
from ghost import Ghost
import time

pygame.init()
height = 600
width = 800
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Pac Man")
darkblue = pygame.Color(0, 0, 139)
running = True
clock = pygame.time.Clock()
black_color = [0, 0, 0]
WHITE = [255, 255, 255]
RED = [255, 0, 0]
vulnerabletimer = 300

food = pygame.transform.scale(pygame.image.load("food.png"), (10, 10))
big_food = pygame.transform.scale(pygame.image.load("big_food.png"), (20, 20))
red_ghost = Ghost("Red_Ghost.png", [350, 250], "Red")
pink_ghost = Ghost("Pink_Ghost.png", [400, 250], "Pink")
orange_ghost = Ghost("Orange_Ghost.png", [350, 300], "Orange")
blue_ghost = Ghost("Blue_Ghost.png", [400, 300], "Blue")
ghosts = [red_ghost, pink_ghost, orange_ghost, blue_ghost]
big_food_eaten = False

changedimage = False
player = Player()
score = 0
lives = 3

# wall = 0
# dot = 1
# empty = 2c


def show_hud(score, lives, color, font, size):
    hud_font = pygame.font.SysFont(font, size)
    hud_surface = hud_font.render(f"Score: {score}    Lives: {lives}", True, color)
    hud_rect = hud_surface.get_rect()
    hud_rect.topleft = (10, 10)
    screen.blit(hud_surface, hud_rect)


def draw_grid(screen):
    for i in range(12):
        for j in range(16):
            if map_grid[i][j] == 0:
                pygame.draw.rect(screen, black_color, (j * 50, i * 50, 50, 50))
            if map_grid[i][j] == 1:
                screen.blit(food, (j * 50 + 20, i * 50 + 20))
            if map_grid[i][j] == 5:
                screen.blit(big_food, (j * 50 + 15, i * 50 + 15))


map_grid = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 5, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 5, 0],
    [0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0],
    [0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0],
    [3, 1, 1, 1, 1, 1, 0, 4, 4, 0, 1, 1, 1, 1, 1, 3],
    [0, 1, 0, 0, 0, 1, 0, 4, 4, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0, 4, 4, 0, 1, 0, 1, 1, 1, 0],
    [3, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 3],
    [0, 1, 0, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0],
    [0, 5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]


def eat_food(x, y):
    global score
    if x % 50 == 0 and y % 50 == 0:
        i = int(y / 50)
        j = int(x / 50)
        if 0 <= i < 12 and 0 <= j < 16:
            if map_grid[i][j] == 1:
                map_grid[i][j] = 2
                score += 1

def eat_big_food(x, y):
    global score
    global big_food_eaten
    if x % 50 == 0 and y % 50 == 0:
        i = int(y / 50)
        j = int(x / 50)
        if 0 <= i < 12 and 0 <= j < 16:
            if map_grid[i][j] == 5:
                map_grid[i][j] = 2
                score += 5
                big_food_eaten = True


def reset_positions():
    # Reset Pac-Man
    player.x = 350
    player.y = 400
    player.x_change = 0
    player.y_change = 0
    player.next_x_change = 0
    player.next_y_change = 0

    spawn_positions = {
        "Red": [350, 250],
        "Pink": [400, 250],
        "Orange": [350, 300],
        "Blue": [400, 300],
    }
    for ghost in ghosts:
        ghost.x, ghost.y = spawn_positions[ghost.name]
        ghost.x_change = 0
        ghost.y_change = 0
        ghost.next_x_change = 0
        ghost.next_y_change = -2.5
        ghost.out_of_box = False


def check_ghost_collision():
    global lives
    player_rect = pygame.Rect(player.x, player.y, 50, 50).inflate(-10, -10)

    for ghost in ghosts:
        if ghost.status == 'Respawning':
            ghost.ghost_timer -= 1
            print(ghost.ghost_timer)
        ghost_rect = pygame.Rect(ghost.x, ghost.y, 50, 50).inflate(-10, -10)
        if player_rect.colliderect(ghost_rect) and big_food_eaten == False:
            lives -= 1
            if lives > 0:
                reset_positions()
                pygame.time.delay(3000)
        elif player_rect.colliderect(ghost_rect) and big_food_eaten == True and ghost.status == "Alive":
            ghost.status = 'Respawning'
        if ghost.status == 'Respawning':
            if ghost.ghost_timer <= 0:
                ghost.ghost_timer = 100
                ghost.status = 'Alive'
                if ghost.name == "Red":
                    red_ghost.image = pygame.transform.scale(pygame.image.load("Red_Ghost.png"), (50, 50))
                    ghost.x, ghost.y = [350, 250]
                    ghost.x_change = 0
                    ghost.y_change = 0
                    ghost.next_x_change = 0
                    ghost.next_y_change = -2.5
                    ghost.out_of_box = False
                if ghost.name == "Pink":
                    pink_ghost.image = pygame.transform.scale(pygame.image.load("Pink_Ghost.png"), (50, 50))
                    ghost.x, ghost.y = [400, 250]
                    ghost.x_change = 0
                    ghost.y_change = 0
                    ghost.next_x_change = 0
                    ghost.next_y_change = -2.5
                    ghost.out_of_box = False
                if ghost.name == "Blue":
                    blue_ghost.image = pygame.transform.scale(pygame.image.load("Blue_Ghost.png"), (50, 50))
                    ghost.x, ghost.y = [350, 300]
                    ghost.x_change = 0
                    ghost.y_change = 0
                    ghost.next_x_change = 0
                    ghost.next_y_change = -2.5
                    ghost.out_of_box = False
                if ghost.name == "Orange":
                    orange_ghost.image = pygame.transform.scale(pygame.image.load("Orange_Ghost.png"), (50, 50))
                    ghost.x, ghost.y = [400, 300]
                    ghost.x_change = 0
                    ghost.y_change = 0
                    ghost.next_x_change = 0
                    ghost.next_y_change = -2.5
                    ghost.out_of_box = False
                pygame.time.delay(100)

def win():
    pygame.draw.rect(screen, (255, 255, 255), (0, 0, 800, 600))
    score_font = pygame.font.SysFont("arial", 100, bold=True)
    score_surface = score_font.render("YOU WIN!", True, (255, 255, 0))
    screen.blit(score_surface, (180, 250))


def lose():
    pygame.draw.rect(screen, (255, 255, 255), (0, 0, 800, 600))
    lose_font = pygame.font.SysFont("arial", 100, bold=True)
    lose_surface = lose_font.render("YOU LOSE!", True, RED)
    screen.blit(lose_surface, (140, 250))


def pass_wall(x, y):
    if x <= 0 and (y == 200 or y == 350) and player.x_change < 0:
        player.x = 750

    elif x >= 750 and (y == 200 or y == 350) and player.x_change > 0:
        player.x = 0


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            player.handle_input(event.key, map_grid)

    pass_wall(player.x, player.y)
    screen.fill(darkblue)

    if score < 98 and lives > 0:
            player.move(map_grid)
            player.move_pacman()
            red_ghost.move(map_grid, player.x, player.y, player.x_change, player.y_change,red_ghost.x,red_ghost.y,big_food_eaten)
            pink_ghost.move(map_grid, player.x, player.y, player.x_change, player.y_change,red_ghost.x,red_ghost.y,big_food_eaten)
            if score >= 25:
                orange_ghost.move(map_grid, player.x, player.y, player.x_change, player.y_change,red_ghost.x,red_ghost.y,big_food_eaten)
            if score >= 10:
                blue_ghost.move(map_grid, player.x, player.y, player.x_change, player.y_change,red_ghost.x,red_ghost.y,big_food_eaten)

            check_ghost_collision()

    draw_grid(screen)
    player.draw(screen)
    orange_ghost.dist_player(player.x, player.y)
    if blue_ghost.status == 'Alive':
        blue_ghost.draw(screen)
    if pink_ghost.status == 'Alive':
        pink_ghost.draw(screen)
    if orange_ghost.status == 'Alive':
        orange_ghost.draw(screen)
    if red_ghost.status == 'Alive':
        red_ghost.draw(screen)

    eat_food(player.x, player.y)
    eat_big_food(player.x, player.y)
    if big_food_eaten == True:
        red_ghost.vulnerable(player.x, player.y, red_ghost, pink_ghost, orange_ghost, blue_ghost)
        pink_ghost.vulnerable(player.x, player.y, red_ghost, pink_ghost, orange_ghost, blue_ghost)
        orange_ghost.vulnerable(player.x, player.y, red_ghost, pink_ghost, orange_ghost, blue_ghost)
        blue_ghost.vulnerable(player.x, player.y, red_ghost, pink_ghost, orange_ghost, blue_ghost)
        if changedimage == False:
            red_ghost.image = pygame.transform.scale(pygame.image.load("Vulnerable_Ghost.png"), (50, 50))
            pink_ghost.image = pygame.transform.scale(pygame.image.load("Vulnerable_Ghost.png"), (50, 50))
            blue_ghost.image = pygame.transform.scale(pygame.image.load("Vulnerable_Ghost.png"), (50, 50))
            orange_ghost.image = pygame.transform.scale(pygame.image.load("Vulnerable_Ghost.png"), (50, 50))
            changedimage = True
        vulnerabletimer -= 1
        if vulnerabletimer <= 0:
            big_food_eaten = False
            red_ghost.image = pygame.transform.scale(pygame.image.load("Red_Ghost.png"), (50, 50))
            pink_ghost.image = pygame.transform.scale(pygame.image.load("Pink_Ghost.png"), (50, 50))
            blue_ghost.image = pygame.transform.scale(pygame.image.load("Blue_Ghost.png"), (50, 50))
            orange_ghost.image = pygame.transform.scale(pygame.image.load("Orange_Ghost.png"), (50, 50))
            vulnerabletimer = 500
            changedimage = False
    if score >= 98:
        win()
    elif lives <= 0:
        lose()

    show_hud(score, lives, WHITE, "arial", 25)

    pygame.display.update()
    clock.tick(45)