import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT 
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

#new phrase for groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    Clock = pygame.time.Clock()
    dt = 0.0    
    

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
        updatable.update(dt)


# old code commented out, works on player-not groups
#        player.draw(screen)
#        player.update(dt)
  

        pygame.display.flip()
    
        dt = Clock.tick(60)/1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

if __name__ == "__main__":
    main()
