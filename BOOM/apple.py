import pygame
class Apples(pygame.sprite.Sprite):
    
    def __init__(self,x,y):
        super().__init__()
        apple_image=pygame.transform.scale(pygame.image.load('images/apple/apple.png'),(35,35)).convert_alpha()
        self.image=apple_image
        self.x=x
        self.y=y
        self.rect=self.image.get_rect(x=self.x,y=self.y)
        self.velocity_x=0
        self.velocity_y=0
        self.onground=False
    def update_rect(self):
        self.rect=self.image.get_rect(x=self.x,y=self.y)
    def fly_out(self,direction):
        if self.velocity_x>=0:
            if direction=='r':
                self.x+=self.velocity_x
                self.y+=self.velocity_y
            else:
                self.x-=self.velocity_x
                self.y+=self.velocity_y
            self.rect=self.image.get_rect(x=self.x,y=self.y)
            self.velocity_y+=0.5
            
            if self.onground==True and self.velocity_x>0:
                self.velocity_x-=1
            self.velocity_x-=0.1
            

    