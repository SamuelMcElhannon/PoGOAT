import pygame
import sys
import math
from levels import LEVEL_1

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GRAY = (150, 150, 150)

# Physics constants
GRAVITY = 0.5
BOUNCE_STRENGTH = 15
MOUSE_SENSITIVITY = 0.2  # Multiplier for mouse rotation

# Create the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pogostick Game")

# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Confine mouse to window and hide cursor
pygame.event.set_grab(True)
pygame.mouse.set_visible(False)

# Load current level
current_level = LEVEL_1
platforms = current_level['platforms']

# Pogo square variables
player_x, player_y = current_level['start_pos']
player_size = 40
velocity_x = 0
velocity_y = 0
rotation_angle = 0  # Angle in degrees

def check_platform_collision(player_rect, velocity_y, platforms):
    """
    Returns True if collision detected with downward movement, else False
    """
    # Only check collision if moving downward
    if velocity_y <= 0:
        return False

    for platform in platforms:
        platform_rect = pygame.Rect(platform)

        # Check if red square overlaps with platform
        if player_rect.colliderect(platform_rect):
            return True

    return False

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                # Toggle mouse grab and visibility on ESC
                current_grab = pygame.event.get_grab()
                pygame.event.set_grab(not current_grab)
                pygame.mouse.set_visible(current_grab)

    # Get relative mouse movement
    mouse_rel_x, mouse_rel_y = pygame.mouse.get_rel()

    # Rotate square based on horizontal mouse movement
    rotation_angle += mouse_rel_x * MOUSE_SENSITIVITY

    # Apply gravity
    velocity_y += GRAVITY

    # Store old position for collision recovery
    old_player_x = player_x
    old_player_y = player_y

    # Update position
    player_x += velocity_x
    player_y += velocity_y

    # Calculate the position of the small red square (collision point) after rotation
    # The red square is at the bottom of the pogostick
    base_size = player_size * 0.3
    pogo_height = player_size * 2

    # Distance from center to the red square (bottom of pogostick)
    distance_to_base = pogo_height / 2 - base_size / 2

    # Calculate rotated position of the red square
    angle_rad = math.radians(rotation_angle)
    base_offset_x = math.sin(angle_rad) * distance_to_base
    base_offset_y = math.cos(angle_rad) * distance_to_base

    # Old and new positions of the red square
    old_base_x = old_player_x + base_offset_x
    old_base_y = old_player_y + base_offset_y
    base_x_pos = player_x + base_offset_x
    base_y_pos = player_y + base_offset_y

    # Create collision rects for the small red square only
    old_player_rect = pygame.Rect(old_base_x - base_size // 2, old_base_y - base_size // 2,
                                  base_size, base_size)
    player_rect = pygame.Rect(base_x_pos - base_size // 2, base_y_pos - base_size // 2,
                              base_size, base_size)

    # Check collision with platforms
    has_collision = check_platform_collision(player_rect, velocity_y, platforms)

    if has_collision:
        # Bounce in the direction the pogostick is facing
        bounce_angle_rad = math.radians(rotation_angle - 180)
        velocity_x = math.sin(bounce_angle_rad) * BOUNCE_STRENGTH
        velocity_y = math.cos(bounce_angle_rad) * BOUNCE_STRENGTH

    # Keep player on screen horizontally
    if player_x < 0:
        player_x = 0
        velocity_x *= -0.5
    if player_x > SCREEN_WIDTH:
        player_x = SCREEN_WIDTH
        velocity_x *= -0.5

    # Clear the screen
    screen.fill(WHITE)

    # Draw all platforms from the level
    for platform in platforms:
        px, py, pw, ph = platform
        pygame.draw.rect(screen, GRAY, (px, py, pw, ph))

    # Create rotated pogo stick surface
    # Make surface larger to fit the whole pogo stick
    pogo_height = player_size * 2
    pogo_width = player_size
    square_surface = pygame.Surface((pogo_width, pogo_height), pygame.SRCALPHA)

    # Draw pogo stick parts (from top to bottom):
    # 1. Large blue rectangle at top (body/handle)
    body_width = pogo_width * 0.8
    body_height = pogo_width * 0.6
    body_x = (pogo_width - body_width) / 2
    body_y = 0
    pygame.draw.rect(square_surface, BLUE, (body_x, body_y, body_width, body_height))

    # 2. Skinnier tall rectangle for the stick
    stick_width = pogo_width * 0.2
    stick_height = pogo_height * 0.7
    stick_x = (pogo_width - stick_width) / 2
    stick_y = body_y + body_height
    pygame.draw.rect(square_surface, GRAY, (stick_x, stick_y, stick_width, stick_height))

    # 3. Small red square at bottom (base/foot)
    base_size = pogo_width * 0.3
    base_x = (pogo_width - base_size) / 2
    base_y = pogo_height - base_size
    pygame.draw.rect(square_surface, RED, (base_x, base_y, base_size, base_size))

    # Rotate the surface
    rotated_surface = pygame.transform.rotate(square_surface, rotation_angle)
    rotated_rect = rotated_surface.get_rect(center=(player_x, player_y))

    # Draw the rotated square
    screen.blit(rotated_surface, rotated_rect)

    # Update the display
    pygame.display.flip()

    # Control frame rate
    clock.tick(FPS)

# Quit the game
pygame.quit()
sys.exit()
