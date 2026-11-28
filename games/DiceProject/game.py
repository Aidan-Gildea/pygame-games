import pygame
import random
import sys

def drawDice(number, centerx, centery):
    pygame.draw.rect(screen, (255,255,255), pygame.Rect(centerx - 125,centery - 125,250,250))
    if number == 1:
        pygame.draw.circle(screen, (0,0,0), (centerx,centery), 30)
    elif number == 2:
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery), 30)
    elif number == 3:
        pygame.draw.circle(screen, (0, 0, 0), (centerx, centery), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 75, centery - 75), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 75, centery + 75), 30)
    elif number == 4:
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery - 60), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery + 60), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery + 60), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery - 60), 30)
    elif number == 5:
        pygame.draw.circle(screen, (0, 0, 0), (centerx, centery), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 75, centery - 75), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 75, centery + 75), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 75, centery + 75), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 75, centery - 75), 30)
    elif number == 6:
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery - 70), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery + 70), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery + 70), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery - 70), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx - 60, centery), 30)
        pygame.draw.circle(screen, (0, 0, 0), (centerx + 60, centery), 30)



pygame.init()
screen = pygame.display.set_mode((800,800))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    rollDice = input("Do you want to roll a dice?(Yes, No)> ")

    if rollDice.upper() == "YES":
        diceNum1 = random.randint(1,6)
        diceNum2 = random.randint(1,6)
        print(f"Your first dice number is {diceNum1}, Your second is {diceNum2}")
        drawDice(diceNum1, 200, 400)
        drawDice(diceNum2, 600, 400)
    else:
        print("Womp Womp")

    pygame.display.flip()
