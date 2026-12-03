from pathlib import Path

files_dir = Path(__file__).parent/'assets'
sprites_dir = files_dir/'sprites'
sounds_dir = files_dir/'sounds'

# character sprites
sprites_round_dir = sprites_dir/'animals'/'Round'
sprites_square_dir = sprites_dir/'animals'/'Square'
character_sprites = []
round_faces = list(sprites_round_dir.iterdir())
squere_face = list(sprites_square_dir.iterdir())

for file in (round_faces + squere_face): # filtering png (there was a 'db' hidden file that cant be removed or seen)
    if file.suffix.lower() == '.png':
        character_sprites.append(file)

# food sprites
food_dir = sprites_dir/'food'
food_list = food_dir.iterdir()
food_sprites = []
for file in (food_list):
    if file.suffix.lower() == '.png':
        food_sprites.append(file)
