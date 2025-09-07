# this allows us to use code from
# the open-source pygame library
# throughout this file
import sys
import pygame
from shot import Shot
from asteroidfield import AsteroidField
from player import Player
from asteroid import Asteroid
from constants import *
def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Shot.containers = (updatable, shots, drawable)
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000
        pygame.Surface.fill(screen, (0, 0, 0))
        updatable.update(dt)
        for thing in drawable:
            thing.draw(screen)
        for asteroid in asteroids:
            for bullet in shots:
                if asteroid.collision(bullet) == True:
                    bullet.kill()
                    asteroid.split()
            if asteroid.collision(player) == True:
                print ("Game over!")
                sys.exit()
        pygame.display.flip()
if __name__ == "__main__":
    main()
