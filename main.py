import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Falling Rectangles")

class Rectangle:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

    def move(self):
        self.y += 0.2

rectangles = [
    Rectangle(100, 150, 60, 40, (255, 0, 0)),
    Rectangle(300, 200, 80, 50, (0, 255, 0)),
    Rectangle(500, 100, 100, 30, (0, 0, 255))
]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    for rect in rectangles:
        rect.draw()
        rect.move()

    pygame.display.update()

pygame.quit()
