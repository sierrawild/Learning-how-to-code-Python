import pygame, math, random
from pathlib import Path
# Constants
WIDTH, HEIGHT = 1920, 1080
WIDTH, HEIGHT = WIDTH/2 , HEIGHT/2 # development only (to see the terminal)
FPS = 60
GAME_TIME = 30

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

# end menu
score_screen = pygame.Surface((WIDTH,HEIGHT), pygame.SRCALPHA)
score_screen.fill("#00FF8C40")

# paths
path = Path(__file__).parent/'assets'
food_dir = path / 'food'
food_sprites = []
for file in food_dir.iterdir():
    if file.suffix.lower() == '.png':
        food_sprites.append(file)

# font's
font = pygame.font.Font(None, 100)
font_time = pygame.font.Font(None, 60)
font_score = pygame.font.Font(None, 300)

# classes
class Fruit(pygame.sprite.Sprite):
    def __init__(self, img, pos: tuple, scale: float, *groups):
        super().__init__(*groups)
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect(center=pos)

class Timer:
    """
    A reusable timer for Pygame projects.

    Measures elapsed time in configurable intervals (milliseconds).
    The default interval is 1000ms (one second).

    start() begins measuring time from the moment it is called.
    update() updates the timer and returns the number of complete intervals (seconds) that have passed
    since the timer started.
    tick() returns True when the number of elapsed intervals changes,
    and False otherwise. For example, fires every second.

    Useful for triggering events after a certain amount of time.
    Something happens every second tick() or after 3s (return from update())
    """
    def __init__(self, interval=1000):
        if interval <= 0:
            raise ValueError("Interval must be greater than zero")
        
        self.start_time = 0
        self.current_time = 0
        self.running = False
        self.last_interval = 0
        self.elapsed = 0
        self.interval = interval
        
    # start timer
    def start(self):
        if self.running == False:
            self.running = True
            self.start_time = pygame.time.get_ticks()
        
    # zero timer
    def stop(self):
        self.running = False
        self.start_time = 0
        self.current_time = 0
        self.last_interval = 0
        self.elapsed = 0
    

    # update timer
    def update(self):
        if self.running:
            self.current_time = pygame.time.get_ticks()
            
            time_passed = self.current_time - self.start_time
            self.elapsed = time_passed // self.interval
            return self.elapsed
        else:
            return None
    
    # return true each interval (for example: each second)
    def tick(self):
        if self.elapsed != self.last_interval:
            self.last_interval = self.elapsed
            return True
        else:
            return False

class Player(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        # images / sprites
        self.image_open = pygame.image.load(path/'hand_open.png').convert_alpha()
        self.image_closed = pygame.image.load(path/'hand_closed.png').convert_alpha()
        self.image = self.image_open
        
        # jam hand
        self.image_splat = pygame.image.load(path/'paint_splat.png').convert()
        self.image_splat.set_colorkey('white')
        self.image_hand_jam = pygame.Surface((64,64), pygame.SRCALPHA)
        self.image_hand_jam.blit(self.image_splat, (0,0))
        self.image_hand_jam.blit(self.image_closed, (0,0))
        self.image_splat.set_alpha(50)
        self.image_hand_jam.blit(self.image_splat, (0,0))
        
        self.rect = self.image.get_rect()
        self.pos = self.rect
        self.timer = Timer(1_500)
        self.squezzing_jam = False
        
    def update(self):
        self.pos = pygame.mouse.get_pos()
        self.rect.center = self.pos
        
        self.timer.update()
        if self.timer.tick():
            self.stop_squezze()
        
    def close_hand(self):
        
        self.image = self.image_closed
        if pygame.sprite.groupcollide(player, fruits, False, True):
            self.squezze_jam()
        
    def open_hand(self):
        self.image = self.image_open
        self.stop_squezze()
        
    def squezze_jam(self):
        self.image = self.image_hand_jam
        self.squezzing_jam = True
        self.timer.start()
        
    def stop_squezze(self):
        self.image = self.image_open
        self.squezzing_jam = False
        self.timer.stop()

class Jar(pygame.sprite.Sprite):
    def __init__(self, scale, pos, font, *groups):
        super().__init__(*groups)
        self.image_jar = pygame.image.load(path/'jar.png').convert_alpha()
        self.image = self.image_jar
        self.image = pygame.transform.scale_by(self.image, scale)
        self.rect = self.image.get_rect(center=pos)
        self.score = 0
        self.font = font
        self.font_color = 'red'
        self.score_surf = self.font.render(f'{self.score}', False, self.font_color)
        x, y = self.image.get_rect().center
        self.score_surf_rect = self.score_surf.get_rect(center=(x, y+20))
        
        # jam drop area
        self.jam_drop = self.rect.copy()
        self.jam_drop.scale_by_ip(0.4, 0.4)
        self.jam_drop = self.jam_drop.move(0, - 80)
        self.alpha = 0
        self.jam_drop_color = (0,250,0,self.alpha)
        self.jam_drop_surf = pygame.Surface((self.jam_drop.size), pygame.SRCALPHA)

    def jam_drop_draw(self):
        self.jam_drop_surf.fill(self.jam_drop_color)
        window.blit(self.jam_drop_surf, (self.jam_drop))
        if self.alpha > 0:
            self.alpha -= 5
        self.jam_drop_color = (0,250,0,self.alpha)
        
    def update(self):
        self.image.fill((0,0,0,0))
        self.image.blit(self.image_jar, (0,0))
        self.score_surf = self.font.render(f'{self.score}', False, self.font_color)
        self.image.blit(self.score_surf,self.score_surf_rect)
        
# functions
def spawn_fruits(size: int, scale, fruit_sprites: list, *group):
    fruits = []
    collision_group = pygame.sprite.Group()
    
    for _ in range(size):
        fruit = Fruit(random.choice(fruit_sprites), (0,0), scale)
        
        for collision_check in range(50):
            x = random.randint(fruit.rect.width//2,int(WIDTH - fruit.rect.width//2))
            y = random.randint(fruit.rect.height//2,int(HEIGHT*0.6))
            
            fruit.rect.center = (x,y)               

            if not pygame.sprite.spritecollide(fruit, collision_group, False):
                fruit.add(*group)
                fruit.add(collision_group)
                fruits.append(fruit)
                break
    return fruits

def restart_game(GAME_TIME, food_sprites, spawn_fruits, fruits, jars, game_timer):
    fruits.empty()
    spawn_fruits(5,0.1, food_sprites, fruits)
    for jar in jars:
        jar.score = 0
    game_timer.stop()
    time_left = GAME_TIME
    game_timer.start()
    playing = True
    score_screen.fill((0,0,0,0))
    score_screen.fill("#00FF8C40")
    return time_left, playing
    
# variables
dt = 0
time_left = GAME_TIME
running = True
playing = True

# groups
fruits = pygame.sprite.Group()
player = pygame.sprite.Group()
jars = pygame.sprite.Group()

# objects
jar1 = Jar(1.0, (int(WIDTH*0.2), HEIGHT*0.9),font, jars)
jar2 = Jar(1.0, (int(WIDTH*0.5), HEIGHT*0.9),font, jars)
jar3 = Jar(1.0, (int(WIDTH*0.8), HEIGHT*0.9),font, jars)
player1 = Player(player)
game_timer = Timer(1000)
game_timer.start()


# main loop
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
                running = False
            if event.key == pygame.K_SPACE:
                playing = not playing
            if event.key == pygame.K_r:
                time_left, playing = restart_game(GAME_TIME, food_sprites, spawn_fruits, fruits, jars, game_timer)

    ### update ###
    if playing:
        player.update()
        # fruit respaw
        if len(fruits) <= 0:
            spawn_fruits(5,0.1, food_sprites, fruits)
        # scoring point's
        for jar in jars:
            if player1.squezzing_jam and jar.jam_drop.colliderect(player1.rect):
                jar.score += 1
                jar.alpha = 150
                player1.stop_squezze()
        # coloring points
        points = []
        for jar in jars:
            points.append(jar.score)
        smallest_value = min(points)
        one_green = False
        for jar in jars:
            if jar.score == smallest_value and not one_green:
                jar.font_color = 'green'
                one_green =  True
            else:
                jar.font_color = 'red'
        # timer
        game_timer.update()
        timer_surf = font_time.render(str(time_left), False, 'black')
        if game_timer.tick():
            time_left -= 1
                
        jars.update()
        if time_left <= 0:
            playing = False
    
    ### draw ###
    window.blit(bg_surf,(0,0))
    fruits.draw(window)
    jars.draw(window)
    for jar in jars:
        jar.jam_drop_draw()
    
    window.blit(timer_surf, (WIDTH*0.9, HEIGHT*0.05))
    player.draw(window)
    
    # screen score
    if not playing:
        final_score = font_score.render(str(smallest_value), False, "#FF7614")
        final_score_rect = final_score.get_rect(center=(WIDTH//2, HEIGHT//2))
        score_screen.blit(final_score,final_score_rect)       
        window.blit(score_screen, (0,0))
    
    pygame.display.flip()
pygame.quit()