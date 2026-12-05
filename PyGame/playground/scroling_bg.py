import pygame
from pathlib import Path

# constants
WIDTH, HEIGHT = 1000, 500

# general setup
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Scrolling bacground')
clock = pygame.Clock()

# paths
bg_path = Path(__file__).parent/'bg'/'full-bg.png'

# vars
dt= 0
speed = 150
# background
bg = pygame.image.load(bg_path).convert()
bg = pygame.transform.scale(bg,(1000,500))
bg_width = bg.get_width()
bg_rect = bg.get_rect()
xoff = 0

running = True
while running:
    dt = clock.tick(60) / 1000
    # even handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    
    
    # scrolling background
    xoff -= speed * dt
    if abs(xoff) >= bg_width:
        xoff = 0 
    
    bg_rect.x = xoff
      
    window.blit(bg, (bg_rect.x, 0))
    window.blit(bg, (bg_rect.x + bg_width, 0))


    pygame.display.flip()
    
pygame.quit()

