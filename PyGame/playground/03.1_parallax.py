import pygame
from pathlib import Path
# constants
WIDTH, HEIGHT = 1024, 512
FPS = 60

# pygame setup
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Parallax')
clock = pygame.Clock()

# paths
bg_layers_paths = []

path = Path(__file__).parent/'bg'/'layers for parallax effect'
for file in sorted(path.glob('*.png')):
    bg_layers_paths.append(file)

# bg images
bg_layers = []
for image in bg_layers_paths:
    img = pygame.image.load(image).convert_alpha()
    img = pygame.transform.scale(img,(WIDTH, HEIGHT))
    bg_layers.append(img)

# vars
xoff = 0   
speed = WIDTH // 10
running = True
while running:
    dt = clock.tick(FPS) / 1000
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # handling keyboard input
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    # update
    xoff -= speed * dt
    if abs(xoff) >= WIDTH:
        xoff = 0
        
    
    # draw
    for index, image in enumerate(bg_layers):
        if index == 0:
            window.blit(image, (0,0))
        elif index == 1:
            window.blit(image, (-300,0))
        else:
            for i in range(10):
                window.blit(image, (xoff * index * 0.3 + WIDTH*i, 0))
            
    
    
                
    pygame.display.flip()
pygame.quit()