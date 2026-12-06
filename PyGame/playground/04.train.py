import pygame

# constants
WIDTH, HEIGHT = 1024, 512
FPS = 60


# pygame setup
pygame.init()
pygame.display.set_caption('Drawing a train')
window = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# class
class car(pygame.sprite.Sprite):
    def __init__(self, size_x, size_y, pos_x, pos_y):
        self.surf = pygame.Surface((size_x,size_y),)
        # self.size_x = size_x
        # self.size_y = size_y  
        # self.pos_x = pos_x
        # self.pos_y = pos_y

# surface        
surf1 = pygame.Surface((300,200), pygame.SRCALPHA)
surf1_w, surf1_h = surf1.get_size()

# drawing on surface
pygame.draw.aacircle(surf1, 'red', (20,20), 50)
pygame.draw.aacircle(surf1, 'tomato', (120,50), 40)

# vars
dt = 0
x = int((WIDTH/2 - (surf1_w/2)))
y =  int((HEIGHT/2 - (surf1_h/2)))

running = True
while running:
    dt = clock.tick(FPS) / 1000
    # event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    
    # update
 
    
    # draw
    window.fill('azure2')
    
    window.blit(surf1,(x, y))
    
    pygame.display.flip()
pygame.quit()