from circleshape import *
from constants import *
import random
from logger import *
from player import *



class Asteroid (CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    
        self.color= "white"
        
        

    def draw(self,screen):

        pygame.draw.circle(screen,self.color,self.position, self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt
    
    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius<= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            asteroid= Asteroid(self.position.x,self.position.y,self.radius-ASTEROID_MIN_RADIUS)
            asteroid.velocity= self.velocity.rotate(random.uniform(20,50))*1.2
            
            asteroid=Asteroid(self.position.x,self.position.y,self.radius-ASTEROID_MIN_RADIUS)
            asteroid.velocity=self.velocity.rotate(random.uniform(20,50)*-1)*1.2
            
            




