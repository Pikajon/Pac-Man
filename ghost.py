import pygame
import math
import random


class Ghost:
    def __init__(self, colour, spawnposition, name):
        self.x = spawnposition[0]
        self.y = spawnposition[1]
        self.speed = 5
        self.image = pygame.transform.scale(pygame.image.load(colour), (50, 50))
        self.colour = colour
        self.name = name
        self.next_x = 0
        self.next_y = 0
        self.x_change = 0
        self.y_change = 0
        self.next_y_change = -2.5
        self.next_x_change = 0
        self.out_of_box = False
        self.ghost_timer = 100
        self.status = 'Alive'

        # Waypoints outlining the green loop around the bottom-left L-block
        self.orange_loop = [
            (50, 500),   # Bottom-left corner (Row 10, Col 1)
            (250, 500),  # Bottom-right of loop (Row 10, Col 5)
            (250, 400),  # Step up (Row 8, Col 5)
            (150, 400),  # Inner corner of L (Row 8, Col 3)
            (150, 300),  # Top-right of L (Row 6, Col 3)
            (50, 300),   # Top-left of L (Row 6, Col 1)
        ]
        self.loop_index = 0

    def check_junction(self, map_grid):
        valid_paths = 0
        directions = [(2.5, 0), (-2.5, 0), (0, 2.5), (0, -2.5)]

        for dx, dy in directions:
            if not self.check_wall(self.x, self.y, dx, dy, map_grid):
                valid_paths += 1

        if valid_paths > 2:
            return True
        if self.check_wall(self.x, self.y, self.x_change, self.y_change, map_grid):
            return True
        if self.x_change == 0 and self.y_change == 0:
            return True

        return False

    def next_path(self, target_x, target_y, map_grid):
        valid_directions = []
        # Priority order: Up, Left, Down, Right (classic Pac-Man tie-breaker)
        directions = [(0, -2.5), (-2.5, 0), (0, 2.5), (2.5, 0)]

        for dx, dy in directions:
            # Prevent 180-degree reversals
            if self.x_change != 0 and dx == -self.x_change:
                continue
            if self.y_change != 0 and dy == -self.y_change:
                continue

            if not self.check_wall(self.x, self.y, dx, dy, map_grid):
                valid_directions.append((dx, dy))

        if len(valid_directions) == 0:
            self.next_x_change = -self.x_change
            self.next_y_change = -self.y_change
            return

        # Pick the valid direction whose next tile is closest to (target_x, target_y)
        best_dir = valid_directions[0]
        min_dist = float("inf")

        for dx, dy in valid_directions:
            # Look one full 50px tile ahead in direction (dx, dy)
            step_x = self.x + (50 if dx > 0 else (-50 if dx < 0 else 0))
            step_y = self.y + (50 if dy > 0 else (-50 if dy < 0 else 0))
            dist = math.hypot(target_x - step_x, target_y - step_y)

            if dist < min_dist:
                min_dist = dist
                best_dir = (dx, dy)

        self.next_x_change = best_dir[0]
        self.next_y_change = best_dir[1]

    def vulnerable_path(self, target_x, target_y, map_grid):
        valid_directions = []
        # Priority order: Up, Left, Down, Right (classic Pac-Man tie-breaker)
        directions = [(0, -2.5), (-2.5, 0), (0, 2.5), (2.5, 0)]

        for dx, dy in directions:
            # Prevent 180-degree reversals
            if self.x_change != 0 and dx == -self.x_change:
                continue
            if self.y_change != 0 and dy == -self.y_change:
                continue

            if not self.check_wall(self.x, self.y, dx, dy, map_grid):
                valid_directions.append((dx, dy))

        if len(valid_directions) == 0:
            self.next_x_change = -self.x_change
            self.next_y_change = -self.y_change
            return

        random_direction = random.choice(valid_directions)
        self.next_x_change = random_direction[0]
        self.next_y_change = random_direction[1]

    def vulnerable(self,player_x,player_y,red_ghost,pink_ghost,orange_ghost,blue_ghost):
        global score
        if player_x % 50 == 0 and player_y % 50 == 0:
            i = int(player_y / 50)
            j = int(player_x / 50)
            if 0 <= i < 12 and 0 <= j < 16:
                self.speed = 2.5



    def dist_player(self, player_x, player_y):
        return math.hypot(player_x - self.x, player_y - self.y)

    def get_orange_target(self):
        target = self.orange_loop[self.loop_index]
        # Advance to the next waypoint once Clyde reaches the current one
        if (self.x, self.y) == target:
            self.loop_index = (self.loop_index + 1) % len(self.orange_loop)
            target = self.orange_loop[self.loop_index]
        return target

    def move(self, map_grid, player_x, player_y, x_change, y_change,red_ghost_x,red_ghost_y,vulnerable):
        if self.x % 50 == 0 and self.y % 50 == 0:
            if self.check_junction(map_grid):
                if vulnerable == True:
                    self.vulnerable_path(player_x,player_y,map_grid)
                if self.name == "Red":
                    self.next_path(player_x, player_y, map_grid)
                elif self.name == "Pink":
                    if x_change == 5:
                        player_x += 200
                    elif x_change == -5:
                        player_x -= 200
                    elif y_change == 5:
                        player_y += 200
                    elif y_change == -5:
                        player_y -= 200
                    self.next_path(player_x, player_y, map_grid)
                elif self.name == "Blue":
                    pahead_x = player_x + 100
                    pahead_y = player_y + 100
                    pivot_x = pahead_x - red_ghost_x
                    pivot_y = pahead_y - red_ghost_y
                    self.next_path(pivot_x, pivot_y, map_grid)
                elif self.name == "Orange":
                    # Loop in the bottom-left green zone when far (> 200px) from Pac-Man
                    if self.dist_player(player_x, player_y) > 400:
                        tx, ty = self.get_orange_target()
                        self.next_path(tx, ty, map_grid)
                    else:
                        # Chase Pac-Man when close
                        self.next_path(player_x, player_y, map_grid)

                self.x_change = self.next_x_change
                self.y_change = self.next_y_change

                if (self.x == 350 or self.x == 400) and self.y == 200:
                    self.out_of_box = True

        self.x += self.x_change
        self.y += self.y_change
        self.next_x = self.x + self.next_x_change
        self.next_y = self.y + self.next_y_change

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def check_wall(self, x, y, x_change, y_change, map_grid):
        next_x = x + x_change
        next_y = y + y_change

        if x_change > 0:
            next_x += 49
        if y_change > 0:
            next_y += 49

        i = int(next_y // 50)
        j = int(next_x // 50)

        # Prevent ghosts from exiting the side wrap-around tunnels (value 3)
        if 0 <= i < 12 and 0 <= j < 16:
            if map_grid[i][j] == 3:
                return True
            if self.out_of_box:
                return map_grid[i][j] == 4 or map_grid[i][j] == 0
            return map_grid[i][j] == 0

        return False
