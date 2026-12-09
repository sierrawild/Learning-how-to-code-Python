import pygame
from pathlib import Path
# Constants
WIDTH, HEIGHT = 1920, 1080
WIDTH, HEIGHT = WIDTH/2 , HEIGHT/2 # development only (to see the terminal)
FPS = 60

# general setup
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Jam Squeeze')
clock = pygame.time.Clock()

# paths
path = Path(__file__).parent

# variables
dt = 0
pause = False

# main loop
running = True
while running:
    dt = clock.tick(FPS) / 1000
    # even handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pause = not pause
                print(pause)
            if event.key == pygame.K_r:
                print('Reset')
                
    # update
    
    
    # draw
    
    
    pygame.display.flip()
pygame.quit()