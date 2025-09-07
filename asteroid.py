import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = random.uniform(20, 50)
            newstroid1_velocity = self.velocity.rotate(random_angle)
            newstroid2_velocity = self.velocity.rotate(-random_angle)
            newstroid_radius = self.radius - ASTEROID_MIN_RADIUS
            newstroid1 = Asteroid(self.position.x, self.position.y, newstroid_radius)
            newstroid2 = Asteroid(self.position.x, self.position.y, newstroid_radius)
            newstroid1.velocity = newstroid1_velocity * 1.2
            newstroid2.velocity = newstroid2_velocity * 1.2