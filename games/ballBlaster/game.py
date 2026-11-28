import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))

red = [255,0,0]
class Obstacle:
    def __init__(self, x,y,width,height, rgb):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        
        self.xVelocity = 0
        self.yVelocity = 0
        self.rgb = rgb

    def draw(self):
        pygame.draw.rect(screen, self.rgb, (self.x, self.y, self.width, self.height))



newSprite = Obstacle(200,200,200,200,red)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((0,0,0))
    newSprite.draw()
    pygame.display.flip()
