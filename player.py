import pygame

from circleshape import CircleShape
from constants import *
from shot import Shot

# Main class for player
class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0.0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt: float) -> None:
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed()

        # left / a
        if keys[pygame.K_a]:
            self.rotate(-dt)
        # right / d
        if keys[pygame.K_d]:
            self.rotate(dt)
        # up / w
        if keys[pygame.K_w]:
            self.move(dt)
        # down / s
        if keys[pygame.K_s]:
            self.move(-dt)
        # shoot
        if keys[pygame.K_SPACE]:
            self.shoot()


    def shoot(self)-> None:
        if self.shot_cooldown > 0:
            return
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        new_shot = Shot(self.position.x, self.position.y)
        new_shot.velocity = pygame.math.Vector2(0, 1) * PLAYER_SHOOT_SPEED
        new_shot.velocity = new_shot.velocity.rotate(self.rotation)
        #new_shot.velocity += PLAYER_SHOOT_SPEED

    
