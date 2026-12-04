import pygame

WIDTH, HEIGHT = 1000, 500
dt= 0

# general setup
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Scrolling bacground')
clock = pygame.Clock()

running = True
while running:
    dt = clock.tick(60)
    
    # even handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
       
            
pygame.quit()

