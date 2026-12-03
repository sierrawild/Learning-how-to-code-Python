import pygame
from path import sounds_dir
# init sound
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

# counting sounds
counting_sounds = {}
for i in range(1,11):
    counting_sounds[f'{i}'] = pygame.mixer.Sound(sounds_dir/f'{i}.ogg')
    
counting_sounds['1'].play()
# print(counting_sounds)