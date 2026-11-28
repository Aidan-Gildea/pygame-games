import pygame
from os.path import join
from random import randint

class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = pygame.Surface((50,50))
        self.image.fill((255,0,0))
        self.rect = self.image.get_frect(center = (100,100))

        self.xvelocity = 0
        self.yvelocity = 0
        self.xspeed = 100


    def update(self, dt, gravity):
        keys = pygame.key.get_pressed()
        xchange = self.xspeed * (int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT]))
        self.xvelocity += xchange
        #if(intersectswith wall)
        #undo xchange
        #xvelocity = 0

        self.xvelocity *= 0.9
        self.rect.x += self.xvelocity * dt


pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 800,800
GRAVITY = 5
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Platformer")

running = True
clock = pygame.time.Clock()

all_sprites = pygame.sprite.Group()
player = Player(all_sprites)

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update(dt, GRAVITY)

    # draw game
    screen.fill('black')

    all_sprites.draw(screen)

    pygame.display.flip()

pygame.quit()
