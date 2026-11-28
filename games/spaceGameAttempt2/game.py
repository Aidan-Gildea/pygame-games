import pygame
# pygame setup
from os.path import join
from random import randint
from math import tan
import images
from images import shipImages, bulletImages, asteroidImages, asteroidRect, explosionImages, explosionImage, \
    bigCloudImages, smallCloudImages

#separate every single thing in the main loop into functions after adding functional asteroids, allow for menu. Also have a fadescreen function


pygame.time.get_ticks()
pygame.init()
pygame.mixer.init()
song = pygame.mixer.music.load(join("Music", "1.mp3"))

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()


my_font = pygame.font.SysFont('Comic Sans MS', 30)

class Explosion(pygame.sprite.Sprite):
    def __init__(self, groups, centerx, centery, scalefactor):
        super().__init__(groups)
        self.imageIndex = 0
        self.explosionTime = 500
        self.image = explosionImage
        self.image = pygame.transform.scale_by(self.image, scalefactor)
        self.rect = self.image.get_frect(center=(centerx, centery))
        self.previousTime = pygame.time.get_ticks()

    def update(self):
        currentTime = pygame.time.get_ticks()

        if currentTime - self.previousTime > self.explosionTime:
            self.kill()

class Bullet(pygame.sprite.Sprite):
    def __init__(self, groups, image, startx, starty, angle, speed):
        super().__init__(groups)
        self.image = image
        self.rect = self.image.get_frect(center = (startx, starty))
        self.angle = angle
        self.xVel, self.yVel = self.GetAcceleration()
        self.xVel *= speed
        self.yVel *= speed
        self.killCount = 0 #will cause double hitting

    def checkCollisions(self, asteroidGroup):
        kill = self.rect.left > SCREEN_WIDTH or self.rect.right < 0 or self.rect.top > SCREEN_HEIGHT or self.rect.bottom < 0
        for i in asteroidGroup.sprites():
            if self.rect.colliderect(i.originalRect):
                return True
        return kill
    def update(self, asteroidGroup):
        self.rect.x += self.xVel
        self.rect.y += self.yVel


    def GetAcceleration(self):
        x = 0
        y = 0
        #get y values

        tempAngle = (self.angle + 90) % 360
        #print(tempAngle)
        #happens to work for x values :/
        if self.angle > 270: #quadrant 4
            x = abs((self.angle - 360) / 90)
        elif self.angle > 180: #quadrant 3
            x = abs((self.angle - 180) / 90)
        elif self.angle > 90: #quadrant 2
            x = -abs((self.angle - 180) / 90)
        else: #quadrant 1
            x = -self.angle / 90


        if tempAngle > 270:  # quadrant 4
            y = abs((tempAngle - 360) / 90)
        elif tempAngle > 180:  # quadrant 3
            y = abs((tempAngle - 180) / 90)
        elif tempAngle > 90:  # quadrant 2
            y = -abs((tempAngle - 180) / 90)
        else:  # quadrant 1
            y = -tempAngle / 90

        return x, y

class Ship(pygame.sprite.Sprite):
    def __init__(self, groups, image, startPosition, rotationSpeed, movementSpeed, maxMovementSpeed, rotationDecay, velocityDecay, rotationCeiling, bulletGroup, bulletImage, bulletSpeed, bulletDelay, bulletKnockback, keys, angle):
        super().__init__(groups)
        self.image = image
        self.original_image = self.image
        self.rect = self.image.get_frect(center = startPosition)
        self.hitbox = self.rect

        self.angle = angle
        self.angleAcceleration = 0
        self.rotationSpeed = rotationSpeed
        self.rotationCeiling = rotationCeiling

        self.health = 10

        self.maxVelocity = maxMovementSpeed
        self.moveSpeed = movementSpeed

        # Y SPEED
        self.currentYVelocity = 0

        # X SPEED
        self.currentXVelocity = 0
        self.rotationDecay = rotationDecay
        self.velocityDecay = velocityDecay

        self.bulletImage = bulletImage

        self.bulletGroup = bulletGroup
        self.bulletSpeed = bulletSpeed
        self.bulletKnockback = bulletKnockback

        self.previousHitTime = pygame.time.get_ticks()


        self.UP_KEY = keys[0]
        self.DOWN_KEY = keys[1]
        self.LEFT_KEY = keys[2]
        self.RIGHT_KEY = keys[3]

        self.bulletDelay = bulletDelay
        self.bulletTimer = pygame.time.get_ticks()

        self.Health = 15

        self.healthbar = Bar(pygame.Rect(0,0, 60, 20), -30, -5, self.Health)

        self.brightness = 0
        self.hitbrightness = 50
        self.previousTime = pygame.time.get_ticks()

    def rotate(self, angle):
        self.angle += angle
        self.angle = self.angle % 360
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_frect(center=self.rect.center)

    def TickPlayerTimer(self):
        currentTime = pygame.time.get_ticks()
        if currentTime - self.bulletTimer > self.bulletDelay:
            self.bulletTimer = currentTime
            return True

        return False
    def update(self, keystate, collideables, screen):

        global running
        #HANDLE ROTATION
        direction = int(keystate[self.LEFT_KEY]) - int(keystate[self.RIGHT_KEY])
        self.angleAcceleration += direction * self.rotationSpeed #get angle acceleration
        #print(self.angle) #temp print statement for debugging lol
        self.CapRotation()
        self.rotate(self.angleAcceleration)



        #HANDLE MOVEMENT
        accelX, accelY = self.GetAcceleration()
        #print(f"accelX: {accelX}, accelY: {accelY}") #temp print statement for debug


        #print(f"xVel: {self.currentXVelocity}, yVel: {self.currentYVelocity}")
        if keystate[self.UP_KEY]:
            self.currentXVelocity += accelX * self.moveSpeed
            self.currentYVelocity += accelY * self.moveSpeed
        else:
            self.currentYVelocity *= self.velocityDecay
            self.currentXVelocity *= self.velocityDecay
        self.CapVelocity()

        self.rect.x += self.currentXVelocity
        self.rect.y += self.currentYVelocity

        #collisions

        self.decreaseBrightness(40, 2)

        time = pygame.time.get_ticks()
        hitasteroid = False
        for asteroid in collideables["asteroids"]:
            if hitasteroid == False: 
                hitasteroid = self.rect.colliderect(asteroid.originalRect)

        if self.hitbox.colliderect(collideables["ships"]) or hitasteroid:
            self.brightness = self.hitbrightness

            if time - self.previousHitTime > 100:
                self.previousHitTime = time
                self.Health -= 0.5
                self.healthbar.update(self.Health)

        for i in collideables["bullets"].sprites():
            if self.hitbox.colliderect(i.rect):
                self.Health -= 2
                i.kill()
                self.healthbar.update(self.Health)
                self.brightness = self.hitbrightness

        self.healthbar.draw(screen, self)
        if self.Health <= 0:
            global explosion_group
            Explosion(explosion_group, self.rect.centerx, self.rect.centery, 1)
            self.kill()

        self.hitbox.center = self.rect.center
        self.BounceOffWalls(speedDampen = 0.6)
        if direction == 0:
            self.angleAcceleration *= self.rotationDecay
            self.currentXVelocity *= self.velocityDecay

        if keystate[self.DOWN_KEY]:
            self.FireBullet()

        self.hitbox.center = self.rect.center
        # self.currentYVelocity += accelY
        # self.rect.Y += self.currentYVelocity
        #

        self.flash()


    def CapRotation(self):
        if self.angleAcceleration > self.rotationCeiling:
            self.angleAcceleration = self.rotationCeiling
        if self.angleAcceleration < -self.rotationCeiling:
            self.angleAcceleration = -self.rotationCeiling

    def flash(self):
        self.image.fill((self.brightness, self.brightness, self.brightness), special_flags=pygame.BLEND_RGB_ADD)

    def decreaseBrightness(self, timeDelayMs, brightnessDecrease):
        if self.brightness <= 0:
            return
        currentTime = pygame.time.get_ticks()
        if currentTime - self.previousTime > timeDelayMs:
            self.brightness -= brightnessDecrease

    def FireBullet(self):
        if self.TickPlayerTimer():

            Bullet(self.bulletGroup,
                   self.bulletImage,
                   self.rect.centerx,
                   self.rect.centery,
                   self.angle,
                   self.bulletSpeed)
            self.currentXVelocity += self.GetAcceleration()[0] * self.moveSpeed * 20 * self.bulletKnockback
            self.currentYVelocity += self.GetAcceleration()[1] * self.moveSpeed * 20 * self.bulletKnockback


    def CapVelocity(self):
        if self.currentXVelocity > self.maxVelocity:
            self.currentXVelocity = self.maxVelocity
        if self.currentXVelocity < -self.maxVelocity:
            self.currentXVelocity = -self.maxVelocity

        if self.currentYVelocity > self.maxVelocity:
            self.currentYVelocity = self.maxVelocity
        if self.currentYVelocity < -self.maxVelocity:
            self.currentYVelocity = -self.maxVelocity

    def GetAcceleration(self):
        x = 0
        y = 0
        #get y values

        tempAngle = (self.angle + 90) % 360
        #print(tempAngle)
        #happens to work for x values :/
        if self.angle > 270: #quadrant 4
            x = abs((self.angle - 360) / 90)
        elif self.angle > 180: #quadrant 3
            x = abs((self.angle - 180) / 90)
        elif self.angle > 90: #quadrant 2
            x = -abs((self.angle - 180) / 90)
        else: #quadrant 1
            x = -self.angle / 90

        if tempAngle > 270:  # quadrant 4
            y = abs((tempAngle - 360) / 90)
        elif tempAngle > 180:  # quadrant 3
            y = abs((tempAngle - 180) / 90)
        elif tempAngle > 90:  # quadrant 2
            y = -abs((tempAngle - 180) / 90)
        else:  # quadrant 1
            y = -tempAngle / 90



        return [x,y]

    def BounceOffWalls(self, speedDampen): #higher speedDampen = less bounce velocity
        if self.hitbox.bottom > SCREEN_HEIGHT:
            self.hitbox.bottom = SCREEN_HEIGHT
            self.currentYVelocity = -self.currentYVelocity * speedDampen
        if self.hitbox.top < 0:
            self.hitbox.top = 0
            self.currentYVelocity = -self.currentYVelocity * speedDampen

        if self.hitbox.left < 0:
            self.hitbox.left = 0
            self.currentXVelocity = -self.currentXVelocity * speedDampen
        elif self.hitbox.right > SCREEN_WIDTH:
            self.hitbox.right = SCREEN_WIDTH
            self.currentXVelocity = -self.currentXVelocity * speedDampen

        self.rect.center = self.hitbox.center

class Asteroid(pygame.sprite.Sprite):
    def __init__(self, groups, image, hitbox, startlocation, level, xVel, yVel, multiplier):
        print(level)
        super().__init__(groups)
        self.image = image
        self.original_image = self.image
        self.health = randint(3, 5) * level
        #personal stat stuff
        self.levelscales = [0.45, 0.55, 0.7]

        self.level = level
        self.rect = pygame.FRect(hitbox.x, hitbox.y, hitbox.width, hitbox.height)
        self.rect.center = startlocation
        if self.level == 2:
            self.rect.x += 60
            self.rect.y += 60
        if self.level == 1:
            self.rect.x += 40
            self.rect.y += 40
        self.resize(level, self.levelscales)
        self.xVel = xVel + randint(0, 15) / 10 - 0.75
        self.yVel = yVel + randint(0, 15) / 10 -0.75
        self.moveSpeed = 1

        #rectangle handling

        self.originalRect = self.rect

        #setting angle
        self.angle = 0
        self.angle_speed = 0
        while self.angle_speed == 0:
            values = [-2, -1, 0, 0, 0, 1, 2]
            self.angle_speed = values[randint(0, 6)]

        #other things
        self.brightness = 0
        self.hitbrightness = 60

        self.hitspeed = 100
        self.previousHitTime = pygame.time.get_ticks()

        self.multiplier = multiplier




        #there is no set brightness timer so the game should decrease in about 60 frames
        self.previousTime = pygame.time.get_ticks()




    def checkCollisions(self, collideables):
        if self.IsHit(collideables):
            return True
        return False

    def IsHit(self, collideables):
        if self.originalRect.colliderect(collideables["player1"]):
            return True
        if self.originalRect.colliderect(collideables["player2"]):
            return True
        for i in collideables["bullets1"].sprites():
            if self.originalRect.colliderect(i.rect):
                self.xVel += i.xVel / (15 * abs(-self.level)) * self.multiplier
                self.yVel += i.yVel / (15 * abs(-self.level))* self.multiplier
                i.kill()
                return True

        for i in collideables["bullets2"].sprites():
            if self.originalRect.colliderect(i.rect):
                self.xVel += i.xVel/ (15 * abs(-self.level))* self.multiplier
                self.yVel += i.yVel/ (15 * abs(-self.level))* self.multiplier
                i.kill()
                return True

        return False
    def update(self, collideables, explosionGroup, asteroidGroup):
        #rotation
        self.angle += self.angle_speed
        self.angle = self.angle % 360

        self.rect.x += self.xVel * self.moveSpeed
        self.rect.y += self.yVel * self.moveSpeed

        #image and resizing/moving for hitbox and other stuff calculations
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_frect(center = self.rect.center)
        self.originalRect.center = self.rect.center

        self.decreaseBrightness(40, 2)

        if self.originalRect.left < 0:
            self.originalRect.x = 0
            self.xVel *= -1
        if self.originalRect.right > SCREEN_WIDTH:
            self.originalRect.right = SCREEN_WIDTH
            self.xVel *= -1

        if self.originalRect.top < 0:
            self.originalRect.top = 0
            self.yVel *= -1
        if self.originalRect.bottom > SCREEN_HEIGHT:
            self.originalRect.bottom = SCREEN_HEIGHT
            self.yVel *= -1


        #hit animation
        if self.checkCollisions(collideables):
            if pygame.time.get_ticks()- self.previousHitTime > self.hitspeed:
                self.brightness = self.hitbrightness
                self.health -= 1
                self.previousHitTime = pygame.time.get_ticks()



        if self.health == 0:
            Explosion(explosionGroup, self.rect.centerx, self.rect.centery, 2*self.levelscales[self.level-1])
            print("asteroid killed")
            Asteroid(asteroidGroup, self.original_image, self.rect, self.rect.center, self.level-1, self.xVel, self.yVel, self.multiplier)
            Asteroid(asteroidGroup, self.original_image, self.rect, self.rect.center, self.level - 1, self.xVel, self.yVel, self.multiplier)

            self.kill()
        self.flash()



        #hit animation

    def flash(self):
        self.image.fill((self.brightness, self.brightness, self.brightness), special_flags=pygame.BLEND_RGB_ADD)

    def decreaseBrightness(self, timeDelayMs, brightnessDecrease):
        if self.brightness <= 0:
            return
        currentTime = pygame.time.get_ticks()
        if currentTime - self.previousTime > timeDelayMs:
            self.brightness -= brightnessDecrease

    def drawText(self, screen):
        text_surface = my_font.render(f'{self.health}', False, (181, 81, 81))
        screen.blit(text_surface, (self.originalRect.centerx - self.originalRect.width / 4, self.originalRect.centery - self.originalRect.height/4))

    def resize(self, level, levelscales):

        if level >= 3:
            self.original_image = pygame.transform.scale_by(self.original_image, levelscales[2])
            self.rect.width *= (levelscales[2])
            self.rect.height *= (levelscales[2])

        elif level == 2:
            self.original_image = pygame.transform.scale_by(self.original_image, levelscales[1])
            self.rect.width *= (levelscales[1]-0.2)
            self.rect.height *= (levelscales[1]-0.2)
        elif level == 1:
            self.original_image = pygame.transform.scale_by(self.original_image, levelscales[0])
            self.rect.width *= (levelscales[0])
            self.rect.height *= (levelscales[0])
        elif level <= 0:
            self.kill()

class Star(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        size = randint(0, 6)
        self.image = pygame.Surface((size, size))
        self.image.fill((255,255,255))
        self.rect = self.image.get_frect(center = (randint(0, SCREEN_WIDTH), randint(0, SCREEN_HEIGHT)))

    def update(self):
        self.rect.x += (randint(0, 2) - 1) / 10
        self.rect.y += (randint(0, 2) - 1) / 10

class Bar():
    def __init__(self, rect, yoff,xoff, maxHealth):
        self.originalRect = rect
        self.yoff = yoff
        self.maxHealth = maxHealth

        self.currentwidth = self.calculateWidth(maxHealth)
        self.xoff = xoff

        self.colors = [(0, 255, 0),
                       (255, 255, 0),
                       (255, 0, 0)]

        self.currHealth = maxHealth
    def update(self, health):
        self.currentwidth = self.calculateWidth(health)
        self.currHealth = health

    def draw(self, screen, parent):
        self.originalRect.x = parent.rect.x + self.xoff
        self.originalRect.y = parent.rect.y + self.yoff

        pygame.draw.rect(surface=screen,
                         color = self.GetColor(),
                         rect = [self.originalRect.x, self.originalRect.y, self.currentwidth, self.originalRect.height]
                         )


    def calculateWidth(self, curr):
       return self.originalRect.width / self.maxHealth * curr

    def GetColor(self):
        if self.currHealth / self.maxHealth > 0.66:
            return self.colors[0]

        elif self.currHealth / self.maxHealth > 0.33:
            return self.colors[1]
        return self.colors[2]

class Cloud(pygame.sprite.Sprite):
    def __init__(self, groups, isSmall, images1, images2):
        super().__init__(groups)
        self.images1 = images1
        self.images2 = images2
        self.isSmall = isSmall
        self.groups = groups

        if not isSmall:
            self.image = self.images1[randint(0, len(self.images1) - 1)]
            self.image = pygame.transform.scale_by(self.image, (randint(7, 13) / 10))

            self.rect = self.image.get_frect(center=(randint(0, SCREEN_WIDTH), randint(0, SCREEN_HEIGHT)))
            for i in range(2):
                Cloud(self.groups, True, self.images1, self.images2)
        else:
            self.image = self.images2[randint(0, len(self.images2) - 1)]
            self.image = pygame.transform.scale_by(self.image, (randint(1, 3) / 10))
            self.rect = self.image.get_frect(center=(randint(0, SCREEN_WIDTH), randint(0, SCREEN_HEIGHT)))

        self.image.set_alpha(randint(30, 50))
    def update(self):
        self.rect.x += (randint(0, 2) - 1) / 10
        self.rect.y += (randint(0, 2) - 1) / 10

class FadeScreen(pygame.sprite.Sprite):
    def __init__(self, groups, fadeSpeed):
        super().__init__(groups)
        self.image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fadeSpeed = fadeSpeed
        self.rect = self.image.get_frect(topleft = (0,0))
        self.image.fill((0,0,0))
        self.previousTime = pygame.time.get_ticks()
        self.alphaValue = 255

    def update(self):
        currentTime = pygame.time.get_ticks()
        if currentTime - self.previousTime >= self.fadeSpeed:
            self.previousTime = currentTime
            self.alphaValue -= 1
            self.image.set_alpha(self.alphaValue)

        if self.alphaValue == 0:
            self.kill()


running = True

sprite_group = pygame.sprite.Group()
player1Bullets = pygame.sprite.Group() # red player
player2Bullets = pygame.sprite.Group() # blue player
red_ship_group = pygame.sprite.Group()
blue_ship_group = pygame.sprite.Group()
asteroid_group = pygame.sprite.Group()
explosion_group = pygame.sprite.Group()
accessories_group = pygame.sprite.Group()
cloud_group = pygame.sprite.Group()
fade_group = pygame.sprite.Group()

healthbar_group = []
red_ship = Ship(groups = red_ship_group,
                   image = shipImages["REDSHIP"],
                   startPosition = (900, 500),
                   rotationSpeed = 0.18,
                   movementSpeed = 0.2,
                   maxMovementSpeed = 3.8,
                   rotationDecay = 0.95,
                   velocityDecay = 0.97,
                   rotationCeiling= 3,
                   bulletGroup = player2Bullets,
                   bulletImage = bulletImages["REDBULLET"],
                   bulletSpeed = 10,
                   bulletDelay = 350,
                   bulletKnockback = -0.05,
                   keys = [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT],
                    angle= 45)

blue_ship = Ship(groups = blue_ship_group,
               image = shipImages["BLUESHIP"],
               startPosition = (100, 100),
               rotationSpeed = 0.18,
               movementSpeed = 0.2,
               maxMovementSpeed = 3.4,
               rotationDecay=0.95,
               velocityDecay = 0.97,
               rotationCeiling=3,
               bulletGroup = player1Bullets,
               bulletImage = bulletImages["BLUEBULLET"],
               bulletSpeed = 10,
               bulletDelay = 350,
               bulletKnockback = -0.05,
               keys = [pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d],
               angle = 225)




def ResetShips():
    red_ship_group.empty()
    blue_ship_group.empty()
    global red_ship
    global blue_ship
    red_ship = Ship(groups = red_ship_group,
                   image = shipImages["REDSHIP"],
                   startPosition = (900, 500),
                   rotationSpeed = 0.18,
                   movementSpeed = 0.2,
                   maxMovementSpeed = 3.8,
                   rotationDecay = 0.95,
                   velocityDecay = 0.97,
                   rotationCeiling= 3,
                   bulletGroup = player2Bullets,
                   bulletImage = bulletImages["REDBULLET"],
                   bulletSpeed = 10,
                   bulletDelay = 350,
                   bulletKnockback = -0.05,
                   keys = [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT],
                    angle= 45)

    blue_ship = Ship(groups = blue_ship_group,
                   image = shipImages["BLUESHIP"],
                   startPosition = (100, 100),
                   rotationSpeed = 0.18,
                   movementSpeed = 0.2,
                   maxMovementSpeed = 3.4,
                   rotationDecay=0.95,
                   velocityDecay = 0.97,
                   rotationCeiling=3,
                   bulletGroup = player1Bullets,
                   bulletImage = bulletImages["BLUEBULLET"],
                   bulletSpeed = 10,
                   bulletDelay = 350,
                   bulletKnockback = -0.05,
                   keys = [pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d],
                   angle = 225)

def ResetAsteroids():
    asteroid_group.empty()

    Asteroid(asteroid_group, asteroidImages[0], asteroidRect[0], (600, 300), 3, 0, 0, 2)
    Asteroid(asteroid_group, asteroidImages[0], asteroidRect[0], (400, 450), 3, 0, 0, 2)


#b = Asteroid(asteroid_group, asteroidImages[0], asteroidRect[0], (200, 500), 2, 0, 0)

blues_collideables = {
    "ships" : red_ship.hitbox,
    "bullets" : player2Bullets,
    "asteroids" : asteroid_group

}

reds_collideables = {
    "ships" : blue_ship,
    "bullets" : player1Bullets,
    "asteroids" : asteroid_group
}

asteroids_collideables = {
    "player1" : red_ship.hitbox,
    "player2" : blue_ship.hitbox,
    "bullets1" : player1Bullets,
    "bullets2" : player2Bullets
}

ResetAsteroids()


for i in range(100):
    Star(accessories_group)

for i in range(3):
    Cloud(cloud_group, False, bigCloudImages, smallCloudImages)

FadeScreen(fade_group, 2)
def EndGame():
    running = False


isSpaceDown = False
pygame.mixer_music.play()
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    cloud_group.draw(screen)

    #update
    asteroid_group.update(asteroids_collideables, explosion_group, asteroid_group)
    red_ship_group.update(pygame.key.get_pressed(), reds_collideables, screen)
    blue_ship_group.update(pygame.key.get_pressed(), blues_collideables, screen)
    cloud_group.update()
    accessories_group.update()


    player1Bullets.update(asteroid_group)
    player2Bullets.update(asteroid_group)
    explosion_group.update()
    #draw

    fade_group.update()

    accessories_group.draw(screen)
    player1Bullets.draw(screen)
    player2Bullets.draw(screen)
    red_ship_group.draw(screen)
    blue_ship_group.draw(screen)
    asteroid_group.draw(screen)
    explosion_group.draw(screen)



    for i in healthbar_group:
        i.draw(screen)

    fade_group.draw(screen)

    if pygame.key.get_pressed()[pygame.K_SPACE]:
        if not isSpaceDown:

            ResetShips()
            FadeScreen(fade_group, 2)
            asteroids_collideables = {
                "player1": red_ship.hitbox,
                "player2": blue_ship.hitbox,
                "bullets1": player1Bullets,
                "bullets2": player2Bullets
            }
            ResetAsteroids()
            blues_collideables = {
                "ships": red_ship.hitbox,
                "bullets": player2Bullets,
                "asteroids": asteroid_group

            }

            reds_collideables = {
                "ships": blue_ship,
                "bullets": player1Bullets,
                "asteroids": asteroid_group
            }

            isSpaceDown = True
    else:
        isSpaceDown = False





    pygame.display.flip()

    clock.tick(60)

pygame.quit()
