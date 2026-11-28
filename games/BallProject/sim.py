import random
import pygame
pygame.init()
class Rect:
    def __init__(self, x, y, xVel, yVel):
        self.x = x
        self.y = y
        self.xVel = xVel
        self.yVel = yVel

    def move(self):
        self.x += self.xVel
        self.y += self.yVel


class Ball(Rect):
    def __init__(self, radius, color, startx, starty, xVel, yVel, gravity):
        super().__init__(startx, starty, xVel, yVel)
        self.radius = radius
        self.color = color
        self.gravity = gravity

    def checkCollision(self, farX, farY):
        if self.x - self.radius <= 0 or self.x + self.radius >= farX:
            self.xVel = -self.xVel
        if self.y - self.radius <= 0 or self.y + self.radius >= farY:
            self.yVel = -self.yVel



    def processMovement(self, screenx, screeny, currentScreen):
        self.checkCollision(screenx, screeny)
        self.processGravity()
        self.move()
        self.drawBall(currentScreen)

    def processGravity(self):
        self.yVel += self.gravity

    def drawBall(self,currentScreen):
        pygame.draw.circle(currentScreen, self.color, (int(self.x), self.y), self.radius)

screen = pygame.display.set_mode((800,800))
clock = pygame.time.Clock()

ball = Ball(
    radius = 15,
    color = (random.randint(1,255), random.randint(1,255), random.randint(1,255)),
    startx = 100,
    starty = 100,
    xVel = random.randint(-10,10),
    yVel = random.randint(-10, 5),
    gravity = random.randint(1,5))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    ###################################

    screen.fill((0,0,0))
    ball.processMovement(800,800, screen);

    ######################################

    pygame.display.flip()

    clock.tick(60)
