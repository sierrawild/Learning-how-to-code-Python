from pathlib import Path

files_dir = Path(__file__).parent/'assets'
sprites_round_dir = files_dir/'sprites'/'animals'/'Round'
sprites_square_dir = files_dir/'sprites'/'animals'/'Square'



character_sprites = []
round_faces = list(sprites_round_dir.iterdir())
squere_face = list(sprites_square_dir.iterdir())

# filtering png (there was a 'db' hidden file that cant be removed or seen)
for file in (round_faces + squere_face):
    if file.suffix.lower() == '.png':
        character_sprites.append(file)

