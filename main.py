import pygame
import time
import sys
from logger import log_state
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField, Asteroid
from logger import log_event
from shot import Shot
import random

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    lives = 3
    level = 1
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    font = pygame.font.SysFont(None, 36)
    score = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for item in asteroids:
            for shot in shots:
                if item.collides_with(shot):
                    score += 10
                    log_event("asteroid_shot")
                    item.split()
                    pygame.sprite.Sprite.kill(shot)
                    if score == 100 * level:
                        level += 1
                        lives += 1
                        asteroid_field.spawn_speed *= 1.5
                      if item.collides_with(player):
                log_event("player_hit")
                lives -= 1
                pygame.sprite.Sprite.kill(item) 
                if lives <= 0:
                    score_surface = font.render(f"Game over! Score: {str(score)}", True, "white")
                    screen.blit(score_surface, (10, 10))
                    pygame.display.flip()
                    time.sleep(2)
                    sys.exit()

        for item in drawable:
            item.draw(screen)
        score_surface = font.render(f"Score: {str(score)}\n Lives: {str(lives)}\n Level: {str(level)}", True, "white")
        screen.blit(score_surface, (10, 10))
        pygame.display.flip()
        dt = (clock.tick(60) / 1000)
    

if __name__ == "__main__":
    main()
