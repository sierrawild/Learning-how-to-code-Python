import pygame, random
# my modules
import path, sound
# my classes
from Player import Player


# constants
WIDTH, HEIGHT = 0, 0
SHAKE_TIME = 1
SHAKE_MAX = 25

xoff, yoff = 0,0
shake_timer = 0

# General setup
pygame.init()
window = pygame.display.set_mode((WIDTH,HEIGHT), pygame.FULLSCREEN)
W, H = pygame.display.get_window_size()
#surfaces
screen = pygame.Surface((W, H))
bg_surf = pygame.Surface((W, H)). convert()

pygame.display.set_caption('Mouse chase')
clock = pygame.time.Clock()
dt = 0
pygame.mouse.set_visible(False)

# palette
bg = '#B2FFFE'
bg2 = '#B2FFCF'
bg_comp = '#FFB2B3'


# player         
player_sprite = random.choice(path.character_sprites)
player = Player((W//2,H//2), player_sprite)
player_group = pygame.sprite.Group()
player_group.add(player)

# food
def spawn_food(W, H):
    foods_sprites_list = random.choices(path.food_sprites, k=5)
    foods = []
    for f in foods_sprites_list:
        foods.append(Player((random.randint(400,W-400),random.randint(400,H-400)),f))
    pick_up_group = pygame.sprite.Group()
    for food in foods:
        food.image = pygame.transform.scale_by(food.image, 0.2)
        food.rect = food.image.get_rect(center=food.rect.center)
        pick_up_group.add(food)
    return pick_up_group

pick_up_group = spawn_food(W, H)


#background
sq_size = 90
bg_random_choice = random.randint(0,1)
if bg_random_choice == 0:
    sq_size = 50
bg_surf.fill(bg)
for col in range(W//sq_size + 1):
    for row in range(H//sq_size + 1):
        if col % 2 == 0 and row % 2 == 0 \
            or col % 2 != 0 and row % 2 != 0:
                if bg_random_choice == 0:
                    pygame.draw.circle(bg_surf,bg2,(col*sq_size, row*sq_size), sq_size*0.4)
                else:
                    pygame.draw.rect(bg_surf, bg2,(col*sq_size, row*sq_size, sq_size*0.8, sq_size*0.8), 0, 20)

# Game state
class GameState():
    def __init__(self):
        self.state = 'collect'
        self.quit = False
        self.points = 0
        
    def collect(self):
        # events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.quit = True
                if event.key == pygame.K_p:
                    player_sprite = random.choice(path.character_sprites)
                    try:
                        player.change_sprite(player_sprite)
                    except pygame.error as e:
                        print(f'File failed to load: {player_sprite}')
                        print(f'Error: {e}')
                    
        ### Update ###
        player.update()          
        
        # collisions
        
        for fruit in pick_up_group:
            # if fruit.rect.colliderect(player.rect):
            if fruit.rect.collidepoint(player.rect.center):
                self.points += 1
                if self.points < 11:
                    sound.counting_sounds[self.points].play()

                random.choice(sound.pops).play()
                pick_up_group.remove(fruit)
        
        
        ### Draw ###
        screen.blit(bg_surf) # blit the background first  
        
        pick_up_group.draw(screen)
        player_group.draw(screen)
        
        window.blit(screen, (xoff, yoff))
        pygame.display.flip()
        
    

game_state = GameState()

# main loop            
running = True
while running:
    if game_state.quit:
        running = False
    
    if len(pick_up_group) == 0:
                pick_up_group = spawn_food(W, H)  
    game_state.collect()

    dt = clock.tick(60) / 1000

print(game_state.points)
pygame.quit()
                