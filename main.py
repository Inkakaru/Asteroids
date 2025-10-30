# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

#set the game clock (fps)
pygame.time.Clock()



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    dt = 0  # Delta time in seconds.

    #Ch2. L8 Step 1: Create sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #player sprite group
    Player.containers = (updatable, drawable)

    #create the player and draw it
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    player.draw(screen)

    #create asteroids group
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    #shots group
    Shot.containers = (shots, updatable, drawable)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        #CH2. L2 Step 5 could really use some more elaboration on this step
        screen.fill((0,0,0,255))  # Fill the screen with black

        #adding player turning
        updatable.update(dt)

        #detect collisions between player and asteroids
        for asteroid in asteroids:
            if player.collide(asteroid):
                print("Game Over!")
                event = pygame.event.Event(pygame.QUIT)
                pygame.event.post(event)
        #collison detection between shots and asteroids
        for shot in shots:
            for asteroid in asteroids:
                if shot.collide(asteroid):
                    shot.kill()
                    asteroid.split()
        

        for thing in drawable:
            thing.draw(screen)

        pygame.display.flip()
        dt_milliseconds = pygame.time.Clock().tick(60)  # Cap the frame rate at 60 FPS.
        dt = dt_milliseconds / 1000.0  # Delta time in seconds.


if __name__ == "__main__":
    main()
