import pygame, asyncio

# CONSTANTS
WIDTH, HEIGHT = 1280, 720
FPS = 60
# pygame setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Name of the game')
clock = pygame.time.Clock()
dt = 0

async def main():
    running = True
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

        ### UPDATE ### -----------------------------------------------------------------------------
        
        
        
        ### DRAW ### -------------------------------------------------------------------------------
        screen.fill("#AEF1AA") # fill the screen with a color to wipe away anything from last frame

        pygame.draw.circle(screen, "red", (640, 360), 50)

        pygame.display.flip()     # put your work on screen
        await asyncio.sleep(0)
        
    pygame.quit()
asyncio.run(main())