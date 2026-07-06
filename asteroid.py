import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "blue", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (dt * self.velocity)
    
    def split(self) -> None:
        self.kill()
        randAngle = random.uniform(20, 50)

        #if smallest size, nothing happens
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        rotate1 = self.velocity.rotate(randAngle)
        rotate2 = self.velocity.rotate(randAngle * -1)
        newRadius = self.radius - ASTEROID_MIN_RADIUS
        newAsteroid1 = Asteroid(self.position.x, self.position.y, newRadius)
        newAsteroid2 = Asteroid(self.position.x, self.position.y, newRadius)
        newAsteroid1.velocity += rotate1 * 1.2
        newAsteroid2.velocity += rotate2 * 1.2

