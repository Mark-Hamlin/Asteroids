import pygame
from player import *
from constants import *
# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
    def update(self, dt):
        # must overriide
        pass
    def collides_with(self,other):
        distance = self.position.distance_to(other.position)
        radius1 = self.radius
        radius2 = other.radius
        if distance <= (radius1 + radius2):
            return True 
        else:
            return False


