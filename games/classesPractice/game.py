import pygame
screen = pygame.display.set_mode((800,800))

class robot:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sayName(self):
        print(f"hello, my name is {self.name}")

    def drawRobot(self):
        pygame.draw.rect(screen, (65,65,65), (100,100,100,100)) #xpos, ypos, width, height



myRobot = robot("Bobby101",20)

while True:
    pygame.display.flip()
    myRobot.drawRobot()
