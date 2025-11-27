import pygame
from constants import *
from logger import log_state
from player import *





def main():

    pygame.init()

    clock = pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player= Player( SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print (f"Screen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")
    while True:
        clock.tick(60)
        dt = clock.tick(60) / 1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        
        
        


    
if __name__ == "__main__":
    main()
