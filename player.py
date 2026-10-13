import pygame

class Player:
	def __init__(self):
		self.size = None
		self.y = 400
		self.x = 350
		self.speed = None
		self.image = pygame.transform.scale(pygame.image.load("pacman.png"), (50,50))
		self.x_change = 0
		self.y_change = 0
		self.next_y_change = 0
		self.next_x_change = 0
		self.move_pending = 0
		self.next_x = 0
		self.next_y = 0

	def check_wall(self, x, y, x_change, y_change, map_grid):
		next_x = x + x_change
		next_y = y + y_change

		# Check the leading edge if moving right or down
		if x_change > 0: next_x += 49
		if y_change > 0: next_y += 49

		i = int(next_y // 50)
		j = int(next_x // 50)

		if 0 <= i < 12 and 0 <= j < 16:
			return map_grid[i][j] == 0
		return False
	def draw(self, screen):
		screen.blit(self.image,(self.x, self.y))

	def handle_input(self, key, map_grid):
		if key == pygame.K_LEFT:
			self.next_x_change = -5
			self.next_y_change = 0
		elif key == pygame.K_RIGHT:
			self.next_x_change = 5
			self.next_y_change = 0
		elif key == pygame.K_UP:
			self.next_y_change = -5
			self.next_x_change = 0
		elif key == pygame.K_DOWN:
			self.next_y_change = 5
			self.next_x_change = 0

	def move(self, map_grid):
		if self.x % 50 == 0 and self.y % 50 == 0:
			# Check if the desired next turn is clear
			if not self.check_wall(self.x, self.y, self.next_x_change, self.next_y_change, map_grid):
				self.x_change = self.next_x_change
				self.y_change = self.next_y_change

				# Update rotation only when the direction successfully changes
				if self.x_change == -5:
					self.image = pygame.transform.flip(
						pygame.transform.scale(pygame.image.load("pacman.png"), (50, 50)), True, False)
				elif self.x_change == 5:
					self.image = pygame.transform.rotate(
						pygame.transform.scale(pygame.image.load("pacman.png"), (50, 50)), 360)
				elif self.y_change == -5:
					self.image = pygame.transform.rotate(
						pygame.transform.scale(pygame.image.load("pacman.png"), (50, 50)), 90)
				elif self.y_change == 5:
					self.image = pygame.transform.rotate(
						pygame.transform.scale(pygame.image.load("pacman.png"), (50, 50)), 270)

			# Check if the current path hits a wall
			if self.check_wall(self.x, self.y, self.x_change, self.y_change, map_grid):
				self.x_change = 0
				self.y_change = 0

		self.x += self.x_change
		self.y += self.y_change
		self.next_x = self.x + self.next_x_change
		self.next_y = self.y + self.next_y_change
		if self.move_pending > 0:
			self.move_pending -= 1




	def move_pacman(self):
		self.move_pending += 10





