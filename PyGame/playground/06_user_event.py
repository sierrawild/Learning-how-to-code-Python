import pygame

# CONSTANTS
WIDTH, HEIGHT = 1280, 720
# pygame setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Name of the game')
clock = pygame.time.Clock()
dt = 0

# USER EVENT'S
USER_EVENT = pygame.USEREVENT # user event
pygame.time.set_timer(USER_EVENT, 1000)
draw_circle = True
event_triggered = 0

running = True
while running:
    dt = clock.tick(60) / 1000 # limits FPS to 60
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Close the window by pressing ESCAPE
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        # USER EVENT
        if event.type == USER_EVENT:
            print(f'User event triggered times: {event_triggered}')
            event_triggered += 1
            draw_circle = not draw_circle

    screen.fill("#AEF1AA") # fill the screen with a color to wipe away anything from last frame

    if draw_circle:
        pygame.draw.circle(screen, "red", (640, 360), 50)

    pygame.display.flip()     # put your work on screen
    
pygame.quit()

''' 
This is user event trigger
Line 12-16 we set up the event and the timer.
In the timer we all the event every 1000 milliseconds (1s)

We catch this event during event handling on line 30 
and decide what is happening after it's triggered

In this case we print to terminal
and switch a bool so we can switch on/off circle drawing
'''