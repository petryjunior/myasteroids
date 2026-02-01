import pygame
from constants import *
from circleshape import CircleShape
import time

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def triple_shot(self):
        # Triple shots should originate from the player's current position and direction,
        # so we need to retrieve the player (if available) and use its state.
        import pygame

        # Try to find the player instance in the game.
        player = None
        # Search containers for a Player instance if possible
        if hasattr(self, "containers"):
            for group in self.containers:
                for sprite in group:
                    from player import Player
                    if isinstance(sprite, Player):
                        player = sprite
                        break
                if player:
                    break

        if player:
            base_pos = player.position
            base_dir = pygame.Vector2(0, 1).rotate(player.rotation)
        else:
            # fallback to shot's position/velocity (should not usually happen)
            base_pos = self.position
            base_dir = self.velocity.normalize() if self.velocity.length() else pygame.Vector2(0,1)

        for angle in [+30, -30]:
            shot = Shot(base_pos.x, base_pos.y)
            shot.velocity = base_dir.rotate(angle) * PLAYER_SHOOT_SPEED
            # Add shot to relevant groups via containers if set
            if hasattr(Shot, "containers"):
                for group in Shot.containers:
                    group.add(shot)
       

