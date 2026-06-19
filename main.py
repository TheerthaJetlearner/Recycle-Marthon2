import pygame
import random
from pygame.locals import *
import time

def changeBackground(img):
    # Change the backgrround
    background = pygame.image.load(img)
    # set its size    
    bg = pygame.tranform.scale(background, (screen_width, screen_height))
    screen.blit(bg,(0,0))

#initialize pygame
pygame.init()
pygame.display.set_caption("Recycle Marathon")
screen_width = 900
screen_height = 700
screen = pygame.display.set_mode([screen_width, screen_height])

class Bin(pygame.sprite.Sprite):
    def __init__(self): #constructor for class Bin
        super().__init__() #constructor for (pygame.sprite.Sprite)
        self.image = pygame.image.load("bin.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(40,60))
        self.rect = self.image.get_rect()

class Recyclable(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale(self.image(30,30))
        self.rect = self.image.get_rect()

class Non_recyclable(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transfrom.scale(self.image, (40,40))
        self.rect = self.image.get_rect()

#list of images for Recyclable class
images =["item1.png","item2.png","item3.png"]

#create sprite groups
item_list = pygame.sprite.Group()
allsprites = pygame.sprite.Group()
plastic_list = pygame.sprites.Group()

#create item sprites
for i in range(50):
    item = Recyclable(random.choice(images))
    #set a random location for the item
    item.rect.x = random.randrange(screen_width)
    item.rect.y = random.randrange(screen_height)
    #add to item list
    item_list.add(item)
    allsprites.add(item)

#create plastic
for i in range(20):
    plastic = Non_recyclable()
    #set a random location for the plastic
    plastic.rect.x = random.randrange(screen_width)
    plastic.rect.y = random.randrange(screen_height()
    #add to item list
    plastic_list.add(plastic)
    allsprites.add(plastic)

#create bin
bin = Bin()
allsprites.add(bin)

#initialize essential variables
#define colour            
WHITE = (255,255,255)
Red = (255,0,0)
                                    
playing = True()
score = 0                                     
#clock
clock = pygame.time.Clock()
#start time
start_time = time.time()                                     
#font to print score on screen
myFont = pygame.font.Sysfont("Times New Roman",22)
timingFont = pygame.font.SysFont("Times New Roman", 22)
text = myFont.render("Score ="+str(0), True, WHITE)

# ----------------- Main Program Loop--------------------
    
                                      

    




    
    
    












