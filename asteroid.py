import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        asteroid_one_vector = self.velocity.rotate(random.uniform(20, 50))
        asteroid_two_vector = self.velocity.rotate(random.uniform(-50, -20))
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_two = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid_one.velocity = asteroid_one_vector * 1.2
        asteroid_two.velocity = asteroid_two_vector * 1.2