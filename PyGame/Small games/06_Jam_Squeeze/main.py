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
pygame.mouse.set_visible(False)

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

# paths
path = Path(__file__).parent/'assets'
food_dir = path / 'food'
food_sprites = []
for file in food_dir.iterdir():
    if file.suffix.lower() == '.png':
        food_sprites.append(file)

# classes
class Fruit(pygame.sprite.Sprite):
    def __init__(self, img, pos: tuple, scale: float, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect(center=pos)
        
class Player(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        
        self.image_open = pygame.image.load(path/'hand_open.png').convert_alpha()
        self.image_closed = pygame.image.load(path/'hand_closed.png').convert_alpha()
        self.image = self.image_open
        self.rect = self.image.get_rect()
        self.pos = self.rect
    
    def update(self):
        self.pos = pygame.mouse.get_pos()
        self.rect.center = self.pos
        
    def close_hand(self):
        self.image = self.image_closed
        
    def open_hand(self):
        self.image = self.image_open

# functions
def spawn_fruits(size: int, scale, fruit_sprites: list, *group):
    fruits = []
    for _ in range(size):
        fruits.append(Fruit(random.choice(fruit_sprites), 
                            (random.randint(50,int(WIDTH*0.8)),
                             random.randint(50,int(HEIGHT*0.6))), 
                            scale, *group))
     

# variables
dt = 0
pause = False

# groups
fruits = pygame.sprite.Group()
player = pygame.sprite.Group()
spawn_fruits(5,0.1, food_sprites, fruits)
player1 = Player(player)


# main loop
running = True
while running:
    dt = clock.tick(FPS) / 1000
    # even handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                player1.close_hand()
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                player1.open_hand()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pause = not pause
                print(pause)
            if event.key == pygame.K_r:
                print('Reset')
                spawn_fruits(5,0.1, food_sprites, fruits)

                
    # update
    player.update()
    
    # draw
    window.blit(bg_surf,(0,0))
    
    fruits.draw(window)
    player.draw(window)
    
    pygame.display.flip()
pygame.quit()