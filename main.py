import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable) # Player is the name of the class, not an instance of it. This must be done before any Player objects are created
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)


    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)
    AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            screen.fill(color="black")

            for shape in drawable:
                shape.draw(screen)

            updatable.update(dt)

            for shape in asteroids:
                if shape.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()

                for shot in shots:
                    if shape.collides_with(shot):
                        log_event("asteroid_shot")
                        shape.split()
                        shot.kill()
            
            pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
