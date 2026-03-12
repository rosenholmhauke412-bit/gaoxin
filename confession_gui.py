import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Confession GUI')

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Firework Class
class Firework:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.particles = []
        self.exploded = False

    def explode(self):
        for _ in range(100):
            self.particles.append([self.x, self.y, random.randint(-2, 2), random.randint(-2, 2)])
        self.exploded = True

    def update(self):
        if self.exploded:
            for particle in self.particles:
                particle[0] += particle[2]  # Update x
                particle[1] += particle[3]  # Update y

    def draw(self, screen):
        for particle in self.particles:
            pygame.draw.circle(screen, RED, (int(particle[0]), int(particle[1])), 3)

# Main Function
if __name__ == '__main__':
    clock = pygame.time.Clock()
    fireworks = []
    confession_text = ''
    font = pygame.font.Font(None, 36)

    while True:
        screen.fill(BLACK)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    firework = Firework(random.randint(50, width-50), height-50)
                    firework.explode()
                    fireworks.append(firework)
                elif event.key == pygame.K_BACKSPACE:
                    confession_text = confession_text[:-1]
                else:
                    confession_text += event.unicode

        # Draw confession text
        text_surface = font.render(confession_text, True, WHITE)
        screen.blit(text_surface, (50, 50))

        # Update and draw fireworks
        for firework in fireworks:
            firework.update()
            firework.draw(screen)

        pygame.display.flip()
        clock.tick(60)