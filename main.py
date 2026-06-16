import pygame
import sys
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT 
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

#new phrase for groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)


# ch 4 L1: Asteroids- adding in the asteroid groups
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
#ch 4 L3: Adding Shots
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidField = AsteroidField()
    Clock = pygame.time.Clock()
    dt = 0.0    
    

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
  #ch4 L4 rate limit
        player.cooldown -= dt
           
        updatable.update(dt)
        for item in asteroids:
            if item.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for bullet in shots:
                if item.collides_with(bullet):
                    log_event("asteroid_shot")
                    bullet.kill()
                    item.split()

        pygame.display.flip()
    
        dt = Clock.tick(60)/1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

if __name__ == "__main__":
    main()
