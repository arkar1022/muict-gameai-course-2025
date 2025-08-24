import pygame
from pygame.math import Vector2

window_width = 1280
window_height = 720


pygame.init()
screen = pygame.display.set_mode((window_width, window_height))
clock = pygame.time.Clock()
running = True

circle_color = (120, 0, 0)
circle_radius = 100

# Start in the center
position = Vector2(window_width / 2, window_height / 2)

# Move slowly at 45°: normalize so speed is consistent
speed = 120  # pixels per second
direction = Vector2(1, 1).normalize()  # 45° down-right
velocity = direction * speed

while running:
    # --- events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # timing
    dt = clock.tick(60) / 1000.0  # seconds since last frame (clamped to 60 FPS)

    # updae
    position += velocity * dt

    # Bounce off left/right
    if position.x - circle_radius <= 0 and velocity.x < 0:
        position.x = circle_radius  # clamp to inside
        velocity.x *= -1
    elif position.x + circle_radius >= window_width and velocity.x > 0:
        position.x = window_width - circle_radius
        velocity.x *= -1

    # Bounce off top/bottom
    if position.y - circle_radius <= 0 and velocity.y < 0:
        position.y = circle_radius
        velocity.y *= -1
    elif position.y + circle_radius >= window_height and velocity.y > 0:
        position.y = window_height - circle_radius
        velocity.y *= -1

    # --- draw ---
    screen.fill("gray")
    pygame.draw.circle(screen, circle_color, (int(position.x), int(position.y)), circle_radius)

    pygame.display.flip()

pygame.quit()
