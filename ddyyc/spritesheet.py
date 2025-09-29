#!
import pygame

pygame.init()
#3 py game elements

screen_width = 800
screen_height = 600
#element 1 the screen wich is initiolized like this
screen = pygame.display.set_mode((screen_width,screen_height))

#seting up the sprite sheetthing idk yet
pygame.display.set_caption('spritesheet')

#upload sprite sheet using file name in a variable
sprite_sheet_image = pygame.image.load('/home/jude/Downloads/knight-6103312_1280-3000591617-1.png.png').convert_alpha()
sprite_sheet_image_2 = pygame.image.load('/home/jude/Downloads/New Piskel-1.png.png').convert_alpha()
sprite_sheet_image3 = pygame.image.load('/home/jude/Downloads/New Piskel-1.png (1).png').convert_alpha()

width = 99
hight = 99
x = 0
y = 185

player = pygame.draw.rect(screen,(255,0,0),(width,hight,x,y))
surface = pygame.Surface(size=(100,1000))


    
scaled_sprite = pygame.transform.scale(sprite_sheet_image_2, (screen_width, screen_height)) 
scaled_sprite2 = pygame.transform.scale(sprite_sheet_image3, (screen_width, screen_height)) 
scaled_player = pygame.transform.scale(sprite_sheet_image, (100,100)) 



run = True

bg = (50,50,50)

# mysurface = screen.blit(player,(x,y))

while run:
    
    screen.fill(bg)
    screen.blit(scaled_sprite,(0,0))
    screen.blit(scaled_sprite2,(0,0))
    screen.blit(scaled_player,(0,185)) #300 is mid platform
    #display sprite sheet that was past defined at cordinates 
    
    
    if pygame.KEYDOWN == pygame.K_1:
        screen.blit(scaled_player,(300,235)) 
         

    
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                screen.blit(scaled_player,(300,235)) 
                 
        if event.type == pygame.QUIT:
            run = False
            if run == False:
                print ("game ran smoothly")
    pygame.display.update()
pygame.quit()