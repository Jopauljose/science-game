import pygame
class Wall(pygame.sprite.Sprite):
    def __init__(self,x,y):
        self.x=x
        self.y=y
        super().__init__()
        self.image=pygame.transform.scale(pygame.image.load('images\walls\wall.png'),(60,200)).convert_alpha()
        self.rect=self.image.get_rect(x=self.x,y=self.y)
        