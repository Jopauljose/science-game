
# Example file showing a basic pygame "game loop"
import pygame
from player import Player
from apple import Apples
from wall import Wall
from floor import Floor
from Physics import Physics
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
pl=Player(x=100,y=170)
aple=Apples(x=120,y=20)
walls=[]
floors=[]
for i in range(4):
    wal=Wall(x=1220,y=0+i*200)
    walls.append(wal)
for i in range(4):
    wal=Wall(x=0,y=0+i*200)
    walls.append(wal)

for i in range(3):
    flor=Floor(x=60+i*200,y=300)
    floors.append(flor)

    for i in range(2):
        flor=Floor(x=600+i*200,y=500)
        floors.append(flor)
for i in range(3):
    flor=Floor(x=60+i*200,y=690)
    floors.append(flor)
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
             if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                if pl.hasobj:
                    pl.throw()
                else:
                    if pl.rect.colliderect(aple.rect):
                        pl.pickup(aple)
        
    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
        pl.run_right()
    if keys[pygame.K_a]:
        pl.run_left()
    if keys[pygame.K_SPACE]:
        pl.apply_booster()
        
    # fill the screen with a color to wipe away anything from last frame
    screen.fill(color=(161, 189, 255))


    #DEBUG SECTION

    # pygame.draw.rect(screen, (255, 0, 0), pl.rect, 2)
    # if aple.rect:
    #     pygame.draw.rect(screen, (0, 255, 0), aple.rect, 2)
    # for floor in floors:
    #     pygame.draw.rect(screen, (0, 0, 255),floor.rect, 2)

    if aple.velocity_x!=0:
        aple.fly_out(pl.last_thrown_direction)
    if pl.hasobj==False:
        Physics.apply_gravity(aple,floors)
        
    else:
        Physics.apply_gravity(pl,floors)
       
    if pl.boosters<25 and pl.onground:
        pl.boosters+=1
    
    # flip() the display to put your work on screen
    screen.blit(pl.image,(pl.x,pl.y))
    for wal in walls:
        screen.blit(wal.image,(wal.x,wal.y))
    for flor in floors:
        screen.blit(flor.image,(flor.x,flor.y))
    if not pl.hasobj:
        screen.blit(aple.image,(aple.x,aple.y))


    font = pygame.font.Font(None, 36)  # None = default font
    value = pl.boosters
    text_surface = font.render(f"Boosters: {value}", True, (227, 23, 0))
    screen.blit(text_surface, (20, 20))
    pygame.display.flip()
    # import time
    # time.sleep(0.1)
    clock.tick(60)  # limits FPS to 60

pygame.quit()