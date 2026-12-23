"""
Displays an FPS counter for debugging Pygame projects.

Parameters:
    clock: Existing pygame.time.Clock object.
    surface: Surface on which to display the counter.
    pos: Position of the counter (default: (10, 10)).
    color: Text color (default: 'white').
    size: Font size (default: 40).

Usage:
    Create an instance outside the game loop:
        fps_counter = FPSCounter(clock, screen)

    Call after drawing and before pygame.display.flip():
        fps_counter.fps()

    Press F9 to toggle visibility.
    The counter is hidden by default.

Requires the main game loop to process Pygame events
and call clock.tick() every frame.
"""

import pygame

class FPSCounter:
    def __init__(self, clock, surface, pos = (10,10), color = 'white', size:int = 40):
        self.clock = clock
        self.surface = surface
        self.pos = pos
        self.color = color
        self.font = pygame.font.Font(None, size)
        
        self.visible = False
        self.key_pressed = False
    def fps(self):
        pressed = pygame.key.get_pressed()[pygame.K_F9]
        if pressed and not self.key_pressed:
            self.visible = not self.visible
        self.key_pressed = pressed
        
        if self.visible:    
            fps = self.clock.get_fps()
            fps_surf = self.font.render(f'FPS: {fps:.1f}', True, self.color)
            self.surface.blit(fps_surf, self.pos)