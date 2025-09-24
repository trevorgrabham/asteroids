import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    py_clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # update player position
        player.update(dt)

        # draw to screen
        screen.fill((0, 0, 0))
        player.draw(screen)
        pygame.display.flip()

        # throttle framerate
        dt = py_clock.tick(60) / 1000


if __name__ == "__main__":
    main()
