import pygame
import sys
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *
from circleshape import *
from shot import *





def main():

    pygame.init()

    clock = pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids,updatable,drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers=(shots,drawable,updatable)
    asteroidfield= AsteroidField()
    player= Player( SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print (f"Screen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")
    while True:

        dt = clock.tick(60) / 1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        updatable.update(dt)
        player.cooldown-= dt
        for obj in asteroids:
            if obj.collide(player):
               log_event("player_hit")
               print("Game over!")
               sys.exit()
        for obj in asteroids:
            for shot in shots:
                if obj.collide(shot):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(obj)
                    pygame.sprite.Sprite.kill(shot)


        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        
        
        


    
if __name__ == "__main__":
    main()
