import pygame
from logger import log_event
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self,screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )
    
    def update(self, dt:float) -> None:
        self.position += self.velocity * dt

    def split(self)-> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            thisAngle = random.uniform(20,50)
            aNewVector = self.velocity.rotate(thisAngle)
            otherNewVector = self.velocity.rotate(-thisAngle)
            newRadius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, newRadius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, newRadius)
            new_asteroid1.velocity += aNewVector * 1.2
            new_asteroid2.velocity += otherNewVector * 1.2
