import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS

class Player(CircleShape):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt=float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt=float) -> None:
        unit_vector = pygame.Vector2(0, 1) # unit vector pointing straight down from (0, 0) to (0, 1). Pygame's screen coordinates reverse the usual Cartesian y direction. Positive y offsets move down, and negative ones move up.
        rotated_vector = unit_vector.rotate(self.rotation) # Rotate the vector by the player's rotation, so it's pointing in the same direction as the player.
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt # the vector is the length the player should move during this frame
        self.position += rotated_with_speed_vector # Add the vector to the player's position to move them.

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return
        
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        unit_vector = unit_vector.rotate(self.rotation)
        unit_vector = unit_vector * PLAYER_SHOOT_SPEED
        shot.velocity = unit_vector

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        elif keys[pygame.K_d]:
            self.rotate(dt)
        elif keys[pygame.K_w]:
            self.move(dt)
        elif keys[pygame.K_s]:
            self.move(-dt)
        elif keys[pygame.K_SPACE]:
            self.shoot_timer -= dt
            self.shoot()