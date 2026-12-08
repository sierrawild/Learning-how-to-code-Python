import pygame

# constants
WIDTH, HEIGHT = 1024, 512
FPS = 60


# pygame setup
pygame.init()
pygame.display.set_caption('Drawing a train')
window = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


# surface        
surf1 = pygame.Surface((300,200), pygame.SRCALPHA)
surf1_w, surf1_h = surf1.get_size()

pause_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
pause_surf.fill((0,0,0,200))

# drawing on surface
pygame.draw.aacircle(surf1, 'red', (20,20), 50)
pygame.draw.aacircle(surf1, 'tomato', (120,50), 40)

# vars
dt = 0
x = int((WIDTH/2 - (surf1_w/2)))
y =  int((HEIGHT/2 - (surf1_h/2)))
paused = False
pause_drawn = False
running = True
while running:
    dt = clock.tick(FPS) / 1000
    # event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                paused = not paused
            if event.key == pygame.K_UP:
                y -= 1
    while paused:
        if not pause_drawn:
            window.blit(pause_surf, (0,0))
        pause_drawn = True
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pause_drawn = False
                        paused = not paused
        pygame.display.flip()
    # update

    
    # draw
    window.fill('azure2')
    
    window.blit(surf1,(x, y))
    
    pygame.display.flip()
pygame.quit()