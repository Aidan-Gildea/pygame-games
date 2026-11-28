
import pygame
from os.path import join
from random import randint

playerFrames = {
    "Climbing":[pygame.image.load(join('images', 'Player', f'climberV2_{i}.png')) for i in range(5)],
    "Jumping":[pygame.image.load(join('images', 'Player', f'flipping_{i}.png')) for i in range(4)],
    "Falling": [pygame.Surface((20, 35)).fill((0,0,0))]
}

cloudFrames = [pygame.image.load(join('images', 'Bg', f'cloud_{i}.png')) for i in range(6)]
wallPieceFrames = [pygame.image.load(join('images', 'Bg', f'wallpiece_{i}.png')) for i in range(3)]
TreeFrames = [pygame.image.load(join('images', 'Bg', 'New Folder', f'tree_{i}.png')) for i in range(2)]
BackwallFrames = [pygame.image.load(join('images', 'Bg', f'backwall{i}.png')) for i in range(5)]
BirdFrames = [pygame.image.load(join('images', 'bird', f'bird_{i}.png')) for i in range(8)]
GGoverlay = pygame.image.load(join('images', 'Bg', 'thing0.png'))
GGoverlay = pygame.transform.scale(GGoverlay, (400, 400))
GGoverlayRect = GGoverlay.get_frect(topleft = (50, 200))

bird_images = [pygame.image.load(join('images', 'bird', f'bird_{i}.png')) for i in range(8)]

isGameRunning = True

def initializeFrames():
    for i in range(len(wallPieceFrames)):
        wallPieceFrames[i] = pygame.transform.scale(wallPieceFrames[i], (10, 10))

def stopGame():
    print("bannaa")
    global running
    running = False

# init all global variables
WALL_WIDTH = 100
scaleFactor = 2
WINDOW_WIDTH, WINDOW_HEIGHT = 500,800
GAMEFALLSPEED = 1.3

clock = pygame.time.Clock()

running = True
clock = pygame.time.Clock()

all_sprites = pygame.sprite.Group()




isGameStarted = False

def startGame(newGroup):
    FadeScreen(newGroup, 1) #roughly a second
    isGameStarted = True

class ScreenShake:
    def __init__(self):
        self.intensity = 0  # Maximum pixel offset for shake
        self.duration = 0   # Frames remaining for shake
        self.offset_x = 0
        self.offset_y = 0

    def start(self, intensity, duration):
        """Begin a screen shake with a given intensity and duration."""
        self.intensity = intensity
        self.duration = duration

    def update(self):
        """Update the shake effect. Decrease duration and calculate offset."""
        if self.duration > 0:
            self.offset_x = randint(-self.intensity, self.intensity)
            self.offset_y = randint(-self.intensity, self.intensity)
            self.duration -= 1
        else:
            self.offset_x = 0
            self.offset_y = 0

class Player(pygame.sprite.Sprite):
    def __init__(self, groups, playerFrames, rect):
        super().__init__(groups)
        self.playerFrames = playerFrames
        self.currentFrame = 0
        self.currentState = "Climbing"
        self.image = self.playerFrames[self.currentState][self.currentFrame]
        self.rect = self.image.get_frect(center = rect)


        self.updateSpeed = 100 #in ms
        self.previousTime = 0

        self.isFacingLeft = False
        self.jumpHeight = 500
        self.verticalSpeed = 500
        self.clickSpeed = 200
        self.previousPressedTime = 0

        self.maxHangTime = 250
        self.fallingSpeed = 27
        self.yVel = 0

    def checkClickUpdate(self):
        return pygame.time.get_ticks() - self.previousPressedTime < self.maxHangTime

    def checkFrameUpdate(self):
        return pygame.time.get_ticks() - self.previousTime > self.updateSpeed

    def changeFrame(self):
        if self.checkFrameUpdate():
            self.previousTime = pygame.time.get_ticks()

            if self.currentState == "Climbing":

                if self.currentFrame >= 4:
                    self.currentFrame = 0
                else:
                    self.currentFrame += 1

            elif self.currentState == "Jumping":
                if self.currentFrame >= 3:
                    self.currentFrame = 0
                else:
                    self.currentFrame += 1

            self.image = self.playerFrames[self.currentState][self.currentFrame]


    def isOnWall(self):
        if self.rect.left <= WALL_WIDTH or self.rect.right >= WINDOW_WIDTH - WALL_WIDTH:
            return True
        return False

    def lockToWall(self):
        self.yVel = 40
        if self.rect.left <= WALL_WIDTH:
            self.rect.x = WALL_WIDTH

            self.isFacingLeft = True
        else:
            self.rect.right = WINDOW_WIDTH - WALL_WIDTH

            self.isFacingLeft = False

        for i in range(len(playerFrames["Climbing"])):
            self.playerFrames["Climbing"][i] = pygame.transform.flip(self.playerFrames["Climbing"][i], True, False)

    def rotateJumpingFrames(self):
        self.playerFrames["Jumping"] = [pygame.transform.flip(self.playerFrames["Jumping"][i], True, False) for i in range(len(self.playerFrames["Jumping"]))]
    def update(self, dt, playerrect, gameMode):
        currentTime = pygame.time.get_ticks()
        imageFlipped = False
        keys = pygame.key.get_pressed()

        if self.currentState == "Jumping":
            if self.isOnWall():
                self.currentState = "Climbing"
                self.lockToWall()

        if keys[pygame.K_SPACE] and self.currentState == "Climbing":
            self.rotateJumpingFrames()
            self.previousPressedTime = currentTime
            self.currentState = "Jumping"
            self.previousPressedTime = pygame.time.get_ticks()

        if keys[pygame.K_SPACE] and self.checkClickUpdate():
            self.yVel = -self.jumpHeight

        if self.currentState == "Jumping":
            self.yVel += self.fallingSpeed

        self.changeFrame()

        if self.currentState == "Jumping":
            if self.isFacingLeft:
                self.direction = 1
            else:
                self.direction = -1

        else:
            self.direction = 0

        self.rect.x += self.direction * self.verticalSpeed * dt
        self.rect.y += self.yVel * dt

        if self.rect.y >= WINDOW_HEIGHT or self.rect.y <= 0:
            stopGame()

class Star(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.dimensions = randint(2,5)
        self.speed = randint(2,4)
        self.image = pygame.Surface((self.dimensions, self.dimensions))
        self.image.fill((255,255,255))
        self.rect = self.image.get_frect(center = (randint(WALL_WIDTH,WINDOW_WIDTH - WALL_WIDTH), randint(0, WINDOW_HEIGHT)))

    def reset(self):
        self.rect.center = (randint(WALL_WIDTH,WINDOW_WIDTH - WALL_WIDTH), 0 - self.dimensions)
        self.speed = randint(2,4)
        self.dimensions = randint(2,5)

    def update(self, dt, playerrect, gameMode):
        self.rect.y += self.speed * dt
        if self.rect.y > WINDOW_HEIGHT + self.rect.height:
            self.reset()

class Cloud(pygame.sprite.Sprite):
    def __init__(self, groups, images):
        super().__init__(groups)
        self.images = images
        self.image = self.images[randint(0, 5)]
        pygame.Surface.set_alpha(self.image, randint(20,80))
        self.image = pygame.transform.scale(self.image, (randint(100, 200), randint(40,70)))
        self.speed = randint(5,10)

        self.rect = self.image.get_frect(center = (randint(0,WINDOW_WIDTH), randint(0, WINDOW_HEIGHT)))


    def reset(self):
        self.rect.midbottom = (randint(0,WINDOW_WIDTH), 0)
        self.image = self.images[randint(0, 5)]
        pygame.Surface.set_alpha(self.image, randint(20, 80))
        self.image = pygame.transform.scale(self.image, (randint(70, 100), randint(40, 70)))

        #self.image = pygame.Surface.set_alpha(self.image, randint(0,100))
        print("Hello")
        self.speed = randint(3,5)


    def update(self, dt, playerrect, gameMode):
        self.rect.y += self.speed * dt
        if self.rect.y > WINDOW_HEIGHT:
            self.reset()

class Sidewall(pygame.sprite.Sprite):
    def __init__(self, groups, rect):
        self.groups = groups
        super().__init__(groups)
        self.image = pygame.Surface((WALL_WIDTH, WINDOW_HEIGHT))
        self.image.fill((0,0,0))

        self.rect = rect

    def update(self, dt, playerrect, gameMode):
        Sidewall(self.groups, self.rect)
        self.kill()

class FadeScreen(pygame.sprite.Sprite):
    def __init__(self, groups, fadeSpeed):
        super().__init__(groups)
        self.image = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.fadeSpeed = fadeSpeed
        self.rect = self.image.get_frect(topleft = (0,0))
        self.image.fill((0,0,0))
        self.previousTime = pygame.time.get_ticks()
        self.alphaValue = 255

    def update(self, dt, playerrect, gameMode):
        currentTime = pygame.time.get_ticks()
        if currentTime - self.previousTime >= self.fadeSpeed:
            self.previousTime = currentTime
            self.alphaValue -= 1
            self.image.set_alpha(self.alphaValue)

        if self.alphaValue == 0:
            self.kill()

class WallPiece(pygame.sprite.Sprite):
    def __init__(self, groups, isLeft, images, fallSpeed, yStartPos):
        super().__init__(groups)
        self.group = groups
        self.images = images
        self.image = images[randint(0,2)] #might cause issues with overindexing, idk tho
        self.image = pygame.transform.scale(self.image, (randint(10, 28), (randint(10, 28 ))))
        self.fallSpeed = fallSpeed
        self.isLeft = isLeft
        if isLeft:
            self.rect = self.image.get_frect(topleft = (WALL_WIDTH, yStartPos))
            self.image = pygame.transform.flip(self.image, False, True)
        else:
            self.image = pygame.transform.flip(self.image, True, True)
            self.rect = self.image.get_frect(topright = (WINDOW_WIDTH - WALL_WIDTH, yStartPos))

    def update(self, dt, playerrect, gameMode):
        self.rect.y += self.fallSpeed
        if self.rect.y > WINDOW_HEIGHT:
            WallPiece(self.group, self.isLeft, self.images, self.fallSpeed, 0)
            self.kill()

class Tree(pygame.sprite.Sprite):
    def __init__(self, groups, images, fallSpeed, additionalTime):
        super().__init__(groups)
        self.images = images
        self.group = groups
        self.image = self.images[randint(0, len(self.images) - 1)]
        self.image = pygame.transform.scale(self.image, (randint(60, 100), randint(30, 50)))
        self.rect = self.image.get_frect()
        if self.returnRandom() == False: #Right
            self.rect.x = WALL_WIDTH
        else:
            self.image = pygame.transform.flip(self.image, True, True)
            self.rect.right = WINDOW_WIDTH - WALL_WIDTH

        self.rect.bottom = 0

        self.previousTime = pygame.time.get_ticks()
        self.targetFireTime = randint(0, 5000) + additionalTime
        self.fallSpeed = fallSpeed
        self.canMove = False
    def update(self, dt, playerrect, gameMode):
        if self.rect.colliderect(playerrect):
            stopGame()
        if not self.canMove:
            if pygame.time.get_ticks() - self.previousTime > self.targetFireTime:
                self.canMove = True
        else:
            self.rect.y += self.fallSpeed
            if self.rect.top > WINDOW_HEIGHT:
                Tree(self.group, self.images, self.fallSpeed, 0)
                self.kill()



    def returnRandom(self):
        newrandom = randint(0, 1)
        if newrandom == 1:
            return True
        return False

class Backwall(pygame.sprite.Sprite):
    def __init__(self, groups, sprites, fallspeed):
        self.groups = groups

        self.brighten = randint(40, 70)
        super().__init__(groups)
        self.rangechange = 3

        self.images = sprites
        self.image = sprites[randint(0, 4)]
        self.image = pygame.transform.scale(self.image, (WINDOW_WIDTH, WINDOW_HEIGHT)) #done for a reason
        self.image.fill((self.brighten, self.brighten, self.brighten), special_flags=pygame.BLEND_RGB_ADD)

        self.rect = self.image.get_frect(bottomleft = (0,0))
        self.fallspeed = fallspeed
        self.i = randint(0, 1)
        self.isXFlipped = False
        if self.i == 0:
            self.isXflipped = True

        self.image = pygame.transform.flip(self.image, self.isXFlipped, False)

    def update(self, dt, playerrect, gameMode):
        self.rect.y += self.fallspeed * dt
        if self.rect.y >= WINDOW_HEIGHT:
            Backwall(self.groups, self.images, (self.fallspeed + randint(-self.rangechange, self.rangechange)))
            self.kill()

class Bird(pygame.sprite.Sprite):
    def __init__(self, groups, images, orientation, speed):
        self.groups = groups
        self.orientation = orientation
        super().__init__(groups)
        self.originalImages = images
        self.images = list(images) # copy, so the shared pictures aren't scaled up again by every new bird
        self.currentFrame = 0
        self.maximages = len(self.images)

        for i in range(self.maximages):
            self.images[i] = pygame.transform.scale_by(self.images[i], 1.5)
            self.images[i] = pygame.transform.flip(self.images[i], orientation, False)

        self.image = self.images[0]

        if orientation:
            self.rect = self.image.get_frect(topleft = (0,randint(0, WINDOW_HEIGHT)))
        else:
            self.rect = self.image.get_frect(topright = (WINDOW_WIDTH,randint(0, WINDOW_HEIGHT)))

        if orientation:
            self.direction = -1
        else:
            self.direction = 1
        self.range = 10
        self.speed = speed

        self.previousTime = pygame.time.get_ticks()
        self.updateTime = randint(200, 300)

    def update(self, dt, playerrect, currentGameMode):
        self.rect.x += self.speed * dt * self.direction
        self.rect.y += 0.2
        currentTime = pygame.time.get_ticks()
        if currentTime - self.previousTime > self.updateTime:
            self.previousTime = currentTime
            self.currentFrame += 1
            if self.currentFrame >= 8:
                self.currentFrame = 0

            self.image = self.images[self.currentFrame]

        if self.rect.x > 800 or self.rect.x < 0:
            if self.orientation == False:
                Bird(self.groups, self.originalImages, True, self.speed + randint(-self.range, self.range))
            else:
                Bird(self.groups, self.originalImages, False, self.speed + randint(-self.range, self.range))

            self.kill()




pygame.init()



screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
bg = pygame.Surface((WINDOW_WIDTH,WINDOW_HEIGHT))
bg.fill((94, 43, 112))

class Birdie(pygame.sprite.Sprite):
    def __init__(self, groups, images, flySpeed, fallSpeed, additionalTime):
        super().__init__(groups)
        self.images = images
        self.group = groups
        self.image = self.images[randint(0, len(self.images) - 1)]
        self.image = pygame.transform.scale(self.image, (randint(60, 100), randint(30, 50)))
        self.rect = self.image.get_frect()
        if self.returnRandom() == False: #Right
            self.rect.x = WALL_WIDTH
        else:
            self.image = pygame.transform.flip(self.image, True, True)
            self.rect.right = WINDOW_WIDTH - WALL_WIDTH

        self.previousTime = pygame.time.get_ticks()
        self.targetFireTime = randint(0, 5000) + additionalTime
        self.fallSpeed = fallSpeed
        self.canMove = False
    def update(self, dt, playerrect, gameMode):
        if not self.canMove:
            if pygame.time.get_ticks() - self.previousTime > self.targetFireTime:
                self.canMove = True
        else:
            self.rect.y += self.fallSpeed
            if self.rect.top > WINDOW_HEIGHT:
                Tree(self.group, self.images, self.fallSpeed, 0)
                self.kill()

    def returnRandom(self):
        b = randint(1, 2)
        if b== 1:
            return True
        return False




# scaling all sprites


for i in range(30):
    Star(all_sprites)

for i in range(15):
    Cloud(all_sprites, cloudFrames)


for j in range(len(playerFrames["Climbing"])):
    playerFrames['Climbing'][j] = pygame.transform.scale_by(playerFrames["Climbing"][j], scaleFactor)
for j in range(len(playerFrames["Jumping"])):
    playerFrames['Jumping'][j] = pygame.transform.scale_by(playerFrames["Jumping"][j], 0.9)
#
# for i in range(2):
#     Backwall(all_sprites, BackwallFrames, 50)

initializeFrames()

# creating all objects

Bird(all_sprites, bird_images, False, 30)

timeAdd = 0
for i in range(6):
    timeAdd += 1
    Tree(all_sprites, TreeFrames, GAMEFALLSPEED, timeAdd * 1000)

wall1 = Sidewall(all_sprites, (0,0, WALL_WIDTH, WINDOW_HEIGHT))
wall2 = Sidewall(all_sprites, (WINDOW_WIDTH - WALL_WIDTH,0, WALL_WIDTH, WINDOW_HEIGHT))

player = Player(all_sprites, playerFrames, (WINDOW_WIDTH - WALL_WIDTH - playerFrames["Climbing"][0].get_width()/2, WINDOW_HEIGHT - 300))

lengths = 0
while wallPieceFrames[0].get_height() * lengths < WINDOW_HEIGHT:
    lengths += 1
    WallPiece(all_sprites, False, wallPieceFrames, GAMEFALLSPEED, wallPieceFrames[0].get_height() * lengths)
    WallPiece(all_sprites, True, wallPieceFrames, GAMEFALLSPEED, wallPieceFrames[0].get_height() * lengths)



# start game
startGame(all_sprites)


currentGameMode = 1
# main gameloop
while running:
    dt = clock.tick(200) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #if isGameStarted:

    all_sprites.update(dt, player.rect, currentGameMode)

    screen.blit(bg)

    all_sprites.draw(screen)

    pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((0,0,0))
    screen.blit(GGoverlay, GGoverlayRect)
    pygame.display.flip()

