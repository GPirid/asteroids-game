import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #initializes pygame
    pygame.init() 
    #sets the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    #game infinite loop
    while True:
        #game logger
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #fill screen with black color
        screen.fill ("black")
        #refreshes screen
        pygame.display.flip()



if __name__ == "__main__":
    main()
