import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #initializes pygame
    pygame.init() 
    #sets the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #initializes game clock
    clock = pygame.time.Clock()
    #delta time = time elapsed since last clock.tick
    dt = 0
    #groups initialization
    updatable, drawable, asteroids, shots = pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group(), pygame.sprite.Group()
    #instances of the Player class will ALL be added to groups specified, same with Asteroid class
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)
    #initializes player to center of the screen
    player = Player (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField ()
    
    

    #game infinite loop
    while True:
        #game logger
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #fill screen with black color
        screen.fill ("black")

        #draws player
        for element in drawable:
            element.draw(screen)
        
        
        #delta time in seconds
        dt = clock.tick(60)/1000
        #updates positions
        updatable.update(dt)
        #checks for colisions
        for asteroid in asteroids:
            if asteroid.collides_with (player):
                log_event("player_hit")
                print ("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        #refreshes screen
        pygame.display.flip()




if __name__ == "__main__":
    main()
