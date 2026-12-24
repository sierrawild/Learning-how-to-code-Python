import pygame, asyncio, random
# my modules
import path, sound, fps_clock
# my classes
from Player import Player

# CONSTANTS
WIDTH, HEIGHT = 1280, 720
FPS = 60

# pygame setup
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Name of the game')
pygame.mouse.set_visible(False)
clock = pygame.time.Clock()
fps_display = fps_clock.FPSCounter(clock=clock, surface=window, color='red')
#surfaces
screen = pygame.Surface((WIDTH, HEIGHT))
bg_surf = pygame.Surface((WIDTH, HEIGHT)). convert()

# player         
player_sprite = random.choice(path.character_sprites)
player = Player((WIDTH//2,HEIGHT//2), player_sprite)
player_group = pygame.sprite.Group()
player_group.add(player)

# palette
bg = '#B2FFFE'
bg2 = '#B2FFCF'
bg_comp = '#FFB2B3'

# food
def spawn_food(W, H):
    foods_sprites_list = random.choices(path.food_sprites, k=3)
    foods = []
    x = 50
    for f in foods_sprites_list:
        foods.append(Player((random.randint(x,W-x),random.randint(x,H-x)),f))
    pick_up_group = pygame.sprite.Group()
    for food in foods:
        food.image = pygame.transform.scale_by(food.image, 0.2)
        food.rect = food.image.get_rect(center=food.rect.center)
        pick_up_group.add(food)
    return pick_up_group



#background
sq_size = 90
bg_random_choice = random.randint(0,1)
if bg_random_choice == 0:
    sq_size = 50
bg_surf.fill(bg)
for col in range(WIDTH//sq_size + 1):
    for row in range(HEIGHT//sq_size + 1):
        if col % 2 == 0 and row % 2 == 0 \
            or col % 2 != 0 and row % 2 != 0:
                if bg_random_choice == 0:
                    pygame.draw.circle(bg_surf,bg2,(col*sq_size, row*sq_size), sq_size*0.4)
                else:
                    pygame.draw.rect(bg_surf, bg2,(col*sq_size, row*sq_size, sq_size*0.8, sq_size*0.8), 0, 20)

# particles
#TODO add particles



async def main():
    dt = 0
    points = 0
    running = True
    pick_up_group = spawn_food(WIDTH, HEIGHT)
    while running:
        dt = clock.tick(FPS) / 1000 # limits FPS to 60
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Close the window by pressing ESCAPE
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    player_sprite = random.choice(path.character_sprites)
                    try:
                        player.change_sprite(player_sprite)
                    except pygame.error as e:
                        print(f'File failed to load: {player_sprite}')
                        print(f'Error: {e}')

        ### UPDATE ### -----------------------------------------------------------------------------
        player.update()          
        # collisions
        
        for fruit in pick_up_group:
            # if fruit.rect.colliderect(player.rect):
            if fruit.rect.collidepoint(player.rect.center):
                points += 1
                if points < 11:
                    sound.counting_sounds[points].play()

                random.choice(sound.pops).play()
                pick_up_group.remove(fruit)
        
        # win the game
        if points >= 10:
            sound.congrats.play()
            points = 0
            #TODO add particles
        
        # add fruits if all are gone
        if len(pick_up_group) == 0:
                        pick_up_group = spawn_food(WIDTH, HEIGHT)
        ### DRAW ### -------------------------------------------------------------------------------
        # screen.blit(bg_surf) # blit the background first  
                
        pick_up_group.draw(screen)
        player_group.draw(screen)
        
        window.blit(screen)
        fps_display.fps()
        pygame.display.flip()     # put your work on screen
        await asyncio.sleep(0)
        
    pygame.quit()
asyncio.run(main())