# Level definitions for pogostick game
# Each level is a dictionary with platforms and starting position

LEVEL_1 = {
    'name': 'Simple Test',
    'platforms': [
        (0, 550, 800, 50),       # Ground platform
        (150, 450, 100, 20),     # Low platform
        (350, 350, 120, 20),     # Mid platform
        (550, 250, 100, 20),     # High platform
        (0, 0, 20, 600),         # Left wall
        (780, 0, 20, 600),       # Right wall
    ],
    'start_pos': (100, 200)
}
