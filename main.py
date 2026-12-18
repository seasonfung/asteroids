from sys import displayhook
from turtle import up
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main() -> None:
    pygame.init()
    # print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    # print("Screen width: 1280")
    # print("Screen height: 720")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0.0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # player1.update(dt)
        updatable.update(dt)

        screen.fill("black")

        # player1.draw(screen)
        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000
        # print(f"{dt}")


if __name__ == "__main__":
    main()
