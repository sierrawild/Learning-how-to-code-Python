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
# class car():
    


# vars
dt = 0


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
    
    
    pygame.display.flip()
pygame.quit()