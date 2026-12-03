import pygame
from path import sounds_dir
# init sound
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

# counting sounds
counting_sounds = {}
for i in range(1,11):
    counting_sounds[f'{i}'] = pygame.mixer.Sound(sounds_dir/f'{i}.ogg')
    
catch = pygame.mixer.Sound(sounds_dir/'catch.ogg')
congrats = pygame.mixer.Sound(sounds_dir/'congratulations.ogg')
pop1 = pygame.mixer.Sound(sounds_dir/'Pop1.wav')
pop2 = pygame.mixer.Sound(sounds_dir/'Pop 2.wav')
pop3 = pygame.mixer.Sound(sounds_dir/'Pop 3.wav')
pops = [pop1, pop2, pop3]