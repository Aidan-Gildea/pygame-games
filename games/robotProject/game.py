import pygame
import time

grey = [53,53,53]
blue = [0,0,30]
darkGrey = [29,29,29]
red = [80,0,0]
white = [200, 200, 200]
pygame.init()
screen = pygame.display.set_mode((800,800))


class Robot:
    def __init__(self, x, y, width, height, eyeOffset, armLength, armWidth, waveDelay, eyeColor):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.eyeOffset = eyeOffset
        self.armLength = armLength
        self.armWidth = armWidth
        self.waveDelay = waveDelay
        self.eyeColor = eyeColor

    def drawRobot(self, turned, eyeColor):
        pygame.draw.rect(screen, eyeColor, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, white, (self.x + self.eyeOffset, self.y  + self.eyeOffset, self.width - 2 * self.eyeOffset, self.height - 2 * self.eyeOffset))
        pygame.draw.rect(screen, eyeColor, (self.x + self.eyeOffset * 1.5, self.y + self.eyeOffset * 1.5, self.width -  3 * self.eyeOffset, self.height - 3 * self.eyeOffset))
        pygame.draw.rect(screen, darkGrey, (self.x, self.y + self.height, self.width * 0.2, self.height * 0.5))
        pygame.draw.rect(screen, darkGrey, (self.x + self.width - self.width * 0.2, self.y + self.height, self.width * 0.2, self.height * 0.5))
        pygame.draw.rect(screen, darkGrey, (self.x + self.width, self.y + self.height * 0.2, self.armWidth, self.armLength))
        if turned:
            pygame.draw.rect(screen, darkGrey,(self.x - self.armLength, self.y + self.height * 0.2, self.armLength, self.armWidth))
        else:
            pygame.draw.rect(screen, darkGrey,(self.x - self.armWidth, self.y + self.height * 0.2, self.armWidth, self.armLength))

    def updateRobot(self):
        if self.waveDelay == 0:
            self.drawRobot(True, self.eyeColor)
            self.waveDelay = 2
        else:
            self.drawRobot(False, self.eyeColor)
            self.waveDelay -= 1


class childRobot(Robot):
    def __init__(self, x, y, width, height, eyeOffset, armLength, armWidth, waveDelay):
        super().__init__(x, y, width, height, eyeOffset, armLength, armWidth, waveDelay, red)







robot = Robot(100,100,200,200, 50, 150, 50, 2, blue)
otherParentRobot = Robot(500,100,200,200, 50, 150, 50, 2, (0,100,0))
childRobot = childRobot(400, 400, 100,100, 25,75, 30, 4)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((255,255,255))

    robot.updateRobot()
    otherParentRobot.updateRobot()
    childRobot.updateRobot()

    pygame.display.flip()
    time.sleep(0.5)

