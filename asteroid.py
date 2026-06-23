import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH

# Main class for asteroids
class Asteroid(CircleShape):


    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt