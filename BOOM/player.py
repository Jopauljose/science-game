import pygame
class Player(pygame.sprite.Sprite):

    def __init__(self,x,y,obj=None):
        super().__init__()
        image_without_apple=pygame.transform.scale(pygame.image.load('images/player/player_without_apple.png'),(72,120)).convert_alpha()
        image_with_apple=pygame.transform.scale(pygame.image.load("images\player\player_with_apple.png"),(72,120)).convert_alpha()
        images={'with_apple':image_with_apple,'without_apple':image_without_apple}
        self.images=images
        self.image=image_without_apple
        self.x=x
        self.y=y
        self.direction='r'
        self.hasobj=False
        self.obj=obj
        self.rect=self.image.get_rect(x=self.x,y=self.y)
        self.speed=10
        self.boosters=25
        self.onground=False
    def set_image(self,direction): #set image according to the direction
        if self.direction!=direction:
            self.image=pygame.transform.flip(self.image,flip_x=True,flip_y=False)
    def pickup(self,apple):
        self.hasobj=True
        self.obj=apple
        if self.direction=='r':
            self.image=self.images['with_apple']
        else:
            self.image=pygame.transform.flip(self.images['with_apple'],flip_x=True,flip_y=False)
        self.obj.rect=None
      
    def throw(self):
      if self.obj!=None:
        self.last_thrown_direction=self.direction
        self.obj.x=self.x
        self.obj.y=self.y
        self.obj.onground=False
        self.obj.velocity_x=10
        self.obj.velocity_y=-7
        if self.direction=='r':
            self.image=self.images['without_apple']
        else:
            self.image=pygame.transform.flip(self.images['without_apple'],flip_x=True,flip_y=False)
        
        self.obj=None
        self.hasobj=False
        
      
    def run_right(self):
        if self.hasobj==False and self.boosters>0:
            self.boosters-=1
        if self.boosters>0:
            self.set_image('r')
            self.direction='r'
            self.x+=self.speed
            self.rect.x=self.x
        
    def run_left(self):
        if self.hasobj==False and self.boosters>0:
            self.boosters-=1
        if self.boosters>0:
            self.set_image('l')
            self.direction='l'
            self.x-=self.speed
            self.rect.x=self.x
    def apply_booster(self):
        if self.boosters>0:
            self.onground=False
            self.y-=15
            self.rect.y=self.y
            self.boosters-=1