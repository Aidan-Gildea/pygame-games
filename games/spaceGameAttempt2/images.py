from os.path import join
import pygame

pygame.font.init()

shipImages = {
    "REDSHIP" : pygame.image.load(join("images", "coloredShip_1.png")),
    "BLUESHIP" : pygame.image.load(join("images", "coloredShip_0.png"))
}

shipScaleFactor = 1
shipImages["REDSHIP"] = pygame.transform.scale_by(shipImages["REDSHIP"],shipScaleFactor)
shipImages["BLUESHIP"] = pygame.transform.scale_by(shipImages["BLUESHIP"],shipScaleFactor)

bulletImages = {
    "REDBULLET" : pygame.image.load(join("images", "bullet_0.png")),
    "BLUEBULLET" : pygame.image.load(join("images", "bullet_1.png"))
}

bulletScaleFactor = 0.4
bulletImages["REDBULLET"] = pygame.transform.scale_by(bulletImages["REDBULLET"], bulletScaleFactor)
bulletImages["BLUEBULLET"] = pygame.transform.scale_by(bulletImages["BLUEBULLET"], bulletScaleFactor)


asteroidImages =[
    pygame.image.load(join("images", "asteroid1.png")) #1
]

explosionImages = [pygame.image.load(join("images", "explosion", f"sprite_0{i}.png")) for i in range(10)]
explosionImage = pygame.image.load(join("images", "explosion", f"sprite_00.png"))

asteroidRect = [
    pygame.Rect(0,0,270, 251) #1
]

bigCloudImages = [pygame.image.load(join("images", 'Clouds', f'cloud{i+1}.png')) for i in range(6)]
smallCloudImages = [pygame.image.load(join("images", 'Clouds', f'small{i+1}.png')) for i in range(4)]


