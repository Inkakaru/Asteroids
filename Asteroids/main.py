# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import Player
from circleshape import CircleShape

#set the game clock (fps)
pygame.time.Clock()
dt = 0

BLACK = (0,0,0)

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        #CH2. L2 Step 5 could really use some more elaboration on this step
        screen.fill(BLACK)  # Fill the screen with black

        #create the player and draw it
        player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        player.draw(screen)






        pygame.display.flip()
        pygame.time.Clock().tick(60)  # Cap the frame rate at 60 FPS.
        dt = pygame.time.Clock().tick() / 1000.0  # Delta time in seconds.


if __name__ == "__main__":
    main()
