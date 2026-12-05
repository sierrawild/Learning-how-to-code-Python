from pathlib import Path

path = Path(__file__).parent/'bg'/'layers for parallax effect'
bg_layers = []
for file in path.glob('*.png'):
    bg_layers.append(file)
    
