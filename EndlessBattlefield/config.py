"config.py - Contains all the configuration settings for the game, such as window dimensions, game settings, player attributes, and enemy attributes. This file centralizes all the constants used throughout the game, making it easier to adjust and maintain the game's parameters."

# Window dimensions
WIDTH = 800
HEIGHT = 600

# Game settings
FPS = 60

# Player settings
PLAYER_INIT_SPEED = 10
PLAYER_INIT_HEALTH = 200
I_FRAME_DURATION = 60  # Duration of invulnerability frames (i-frames) in frames (e.g., 60 frames = 1 second at 60 FPS)
TEMP_MOUSE_DAMAGE = 10000  # Temporary damage dealt to enemies when clicked, until weapons are implemented in Items.py

# Enemy settings
ENEMY_SPAWN_RATE = 0.008  # Chance to spawn an enemy each frame
MAX_ENEMIES = 50  # Maximum number of enemies on screen at once.
# CAUTION : There is an O(n^2) collision check between enemies in main.py, so increasing this too much can cause performance issues. Consider implementing spatial partitioning or other optimization techniques if you want to increase this significantly.
