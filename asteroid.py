import pygame

from logger import log_event

import random

from circleshape import CircleShape

from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_angle = random.uniform(20, 50)
            new_vector_one = self.velocity.rotate(split_angle)
            new_vector_two = self.velocity.rotate(-split_angle)
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_one = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_two = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_one.velocity = 1.2 * new_vector_one
            new_asteroid_two.velocity = 1.2 * new_vector_two
