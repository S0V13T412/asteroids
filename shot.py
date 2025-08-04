from circleshape import *
from constants import *

class Shot(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.position = pygame.Vector2(x, y)
        self.rotation = 0

    def rotate(self, dt):
        self.rotation += PLAYER_SHOOT_SPEED * dt

    def draw(self, screen):
        temp_position = (int(self.position.x),int(self.position.y))
        pygame.draw.circle(screen, "white", temp_position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt