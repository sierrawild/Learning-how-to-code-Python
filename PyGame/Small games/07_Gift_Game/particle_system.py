"""
USAGE
-----

1. Create a transparent surface matching the screen size:

    particle_surf = pygame.Surface(screen.get_size(), pygame.SRCALPHA)

2. Create a particle system:

    particles = ParticleSystem(particle_surf, color='red')

3. Emit particles when needed:

    particles.emit(pos)

4. Update particles every frame, using dt in seconds:

    particles.update(dt)

5. Clear the transparent surface, draw particles and blit:

    particle_surf.fill((0, 0, 0, 0))
    particles.draw()
    screen.blit(particle_surf, (0, 0))

PARAMETERS
----------

surface         : Surface with SRCALPHA enabled.

color           : Particle colour. Default: 'white'.

direction_range : Maximum velocity in pixels per second for each
                  direction (left, right, up, down).
                  Default: (180, 180, 180, 180).

radius          : Initial particle radius in pixels. Default: 10.

shrink_time     : Radius reduction in pixels per second. Default: 12.

spawn_interval  : Seconds between particle spawns. Default: 0.01.

NOTES
-----

- Create separate instances for different particle effects.
- Always call update(), even when not emitting particles.
- Multiple systems can share the same transparent surface.
- Clear the shared surface only once, before drawing all systems.
- Particles fade slowly at first and more rapidly towards the
  end of their lifetime using a square-root opacity curve.
- Particle lifetime equals radius divided by shrink_time.
- Keep spawn_interval, radius and shrink_time greater than zero.
- Use non-negative integers for direction_range.
- Movement and shrinking are frame-rate independent.
- Emission catch-up is limited at very low frame rates and
  after periods of inactivity.
- Overlapping particles on the same surface do not alpha blend
  with each other.
- Keyword arguments are recommended when creating instances.
"""

import pygame, random

class ParticleSystem:
    def __init__(self, surface: pygame.Surface, color='white', direction_range: tuple[int,int,int,int]=(180,180,180,180), radius: int=10, shrink_rate: int = 12, spawn_interval: float = 0.01):
        self.particles = []
        self.surface = surface
        self.color = pygame.Color(color)
        self.radius = radius
        self.direction_range = direction_range
        self.spawn_interval = spawn_interval
        self.timer = 0
        self.shrink_rate = shrink_rate
        
    def update(self, dt):
        self.timer += dt
        if self.timer > self.spawn_interval * 6:
            self.timer = self.spawn_interval
        for particle in self.particles:
            particle['pos'][0] += particle['velocity'][0] * dt
            particle['pos'][1] += particle['velocity'][1] * dt
            particle['radius'] -= self.shrink_rate * dt
            
        self.delete_particles()
        
    def draw(self):
        for particle in self.particles:
            ratio = particle['radius'] / self.radius
            alpha = int(255 * ratio ** 0.5)
            self.color.a = alpha
            pygame.draw.circle(self.surface, self.color, particle['pos'], int(particle['radius']))
        
    def emit(self, pos: tuple[float,float]):
        while self.timer >= self.spawn_interval:
            pos_x = pos[0]
            pos_y = pos[1]
            velocity_x = random.randint(-self.direction_range[0], self.direction_range[1])
            velocity_y = random.randint(-self.direction_range[2], self.direction_range[3])
            particle_circle = {'pos': [pos_x, pos_y], 'radius': self.radius, 'velocity': [velocity_x, velocity_y]}
            self.particles.append(particle_circle)
            self.timer -= self.spawn_interval

    def delete_particles(self):
        particle_copy = [particle for particle in self.particles if particle['radius'] > 0]
        self.particles = particle_copy    