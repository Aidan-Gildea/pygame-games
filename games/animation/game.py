import pygame
from os.path import join
pygame.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# set framerate
clock = pygame.time.Clock()
FPS = 50

move = 0

player_frames = [pygame.image.load(join("img","player","run_0.png")), pygame.image.load(join("img","player","run_1.png"))]
background_frames = [pygame.image.load(join("img","bg","background0.png")) for i in range(2)]

for i in range(2):
    player_frames[i] = pygame.transform.scale(player_frames[i], (200,200))
    background_frames[i] = pygame.transform.scale(background_frames[i], (WINDOW_WIDTH, WINDOW_HEIGHT))



change_frame_event = pygame.event.custom_type()
pygame.time.set_timer(change_frame_event, 500)

currentFrame = False
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == change_frame_event:
            currentFrame = not currentFrame

    clock.tick(FPS)
    screen.blit(background_frames[0], (0-move, 0))
    screen.blit(background_frames[1], (800-move, 0))

    if move == 800:
        move = 0

    else:
        move+=1

    if currentFrame:
        screen.blit(player_frames[0], (200,200))
    else:
        screen.blit(player_frames[1], (200,200))
    pygame.display.flip()
