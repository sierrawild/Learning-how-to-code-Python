import pygame, math, random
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

# background
bg_surf = pygame.Surface((WIDTH, HEIGHT))
bg_surf.fill("#EFFFF8")
bg_size = 50
for row in range(math.ceil(WIDTH/bg_size)):
    for col in range(math.ceil(HEIGHT/bg_size)):
        # turo rudi patern
        if col % 2 == 0:
            pygame.draw.aacircle(bg_surf, "#FF7878", (row*bg_size+bg_size/3,col*bg_size+bg_size/3), bg_size/3)
        else:
            pygame.draw.aacircle(bg_surf, "#FF7878", ((row*bg_size-bg_size/2)+bg_size/3,col*bg_size+bg_size/3), bg_size/3)


# classes
class Fruit(pygame.sprite.Sprite):
    def __init__(self, img, pos: tuple, scale: float, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect(center=pos)

# functions
def spawn_fruits(size: int, scale, fruit_sprites: list, *group):
    fruits = []
    for _ in range(size):
        fruits.append(Fruit(random.choice(fruit_sprites), 
                            (random.randint(50,int(WIDTH*0.8)),
                             random.randint(50,int(HEIGHT*0.6))), 
                            scale, *group))
     
# paths
path = Path(__file__).parent/'assets'
food_dir = path / 'food'
food_sprites = []
for file in food_dir.iterdir():
    if file.suffix.lower() == '.png':
        food_sprites.append(file)

# variables
dt = 0
pause = False

fruits = pygame.sprite.Group()
spawn_fruits(5,0.1, food_sprites, fruits)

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
                spawn_fruits(5,0.1, food_sprites, fruits)

                
    # update
    
    
    # draw
    window.blit(bg_surf,(0,0))

    fruits.draw(window)
    
    pygame.display.flip()
pygame.quit()