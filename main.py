import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    py_clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    Player.containers = (updatable, drawable)
    Shot.containers = (updatable, drawable, shots)

    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # updates
        updatable.update(dt)
        for shot in shots:
            for asteroid in asteroids:
                if shot.collided(asteroid):
                    asteroid.kill()
                    shot.kill()
        for asteroid in asteroids:
            if player.collided(asteroid):
                print("Game over!")
                return

        # draw to screen
        screen.fill((0, 0, 0))
        for to_draw in drawable:
            to_draw.draw(screen)
        pygame.display.flip()

        # throttle framerate
        dt = py_clock.tick(60) / 1000


if __name__ == "__main__":
    main()
