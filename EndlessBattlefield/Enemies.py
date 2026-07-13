"Enemies.py - Defines the Enemy class, which represents the various types of enemies in the game. Each enemy has attributes for health, damage, speed, and knockback, as well as methods for movement, drawing, and collision detection. The file also defines specific enemy variants with different stats and behaviors."

import random as rd

import pygame as pg


class Enemy:
    def __init__(
        self,
        x: int,
        y: int,
        variant: str,
        image: pg.Surface,
        color: tuple,
        hp: int,
        damage: int,
        speed: int,
        chance: float,
        knockback: int = 10,
        movable=True,
        collidable=False,
        shoots=False,
    ):
        self.image = image  # Image attributes should be pg.Surface((20, 20)) or similar
        self.rect = self.image.get_rect()
        self.color = color
        self.image.fill(color)
        self.rect.x = x
        self.rect.y = y
        self.variant = variant
        self.knockback = knockback
        self.hp = hp
        self.damage = damage
        self.speed = speed
        self.chance = chance  # Chance to spawn, used in main.py when spawning enemies. Higher chance means more likely to spawn.

        # Special attributes for certain enemy types
        self.movable = (
            movable  # If false, the enemy won't move and can't be pushed by others
        )
        self.collidable = collidable  # If true the enemy can become a solid obstacle that blocks player movement
        self.shoots = shoots  # If true, the enemy can shoot projectiles at the player, which would require additional attributes and methods to handle shooting behavior and projectile management. Used for ranged enemies.

    def move(self, player_pos):
        # Move towards the player
        if self.rect.x < player_pos[0]:  # Move right
            self.rect.x += self.speed
        elif self.rect.x > player_pos[0]:  # Move left
            self.rect.x -= self.speed
        if self.rect.y < player_pos[1]:  # Move down
            self.rect.y += self.speed
        elif self.rect.y > player_pos[1]:  # Move up
            self.rect.y -= self.speed
        # Enemies don't have to stay within bounds, they can go off-screen and game can do off-screen spawning

    def separate_from_enemies(self, enemies):
        if not self.movable:
            return

        for other in enemies:
            if self is other:
                continue

            if self.rect.colliderect(other.rect):
                dx = self.rect.centerx - other.rect.centerx
                dy = self.rect.centery - other.rect.centery

                if dx != 0:
                    self.rect.x += 1 if dx > 0 else -1

                if dy != 0:
                    self.rect.y += 1 if dy > 0 else -1

    # def check_collision_enemy(self, enemy):
    #     "Check collision with another enemy (for rock/mountain interactions, etc.) to prevent enmies from overlapping each other."
    #     return self.rect.colliderect(enemy.rect)

    def spawn_copy(self, x, y):
        return Enemy(
            x,
            y,
            self.variant,
            self.image.copy(),
            self.color,
            self.hp,
            self.damage,
            self.speed,
            self.chance,
            self.knockback,
            self.movable,
            self.collidable,
            self.shoots,
        )

    def draw(self, screen: pg.Surface):
        screen.blit(self.image, self.rect)


regular = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "regular",
    pg.Surface((22, 22)),
    (255, 0, 0),  # Red
    100,
    10,
    2,
    0.5,
    knockback=10,
)
"The basic enemy type that has balanced stats. It moves at a moderate speed, has moderate health, and deals moderate damage. The knockback is also balanced, allowing it to stay close to the player but still be pushed back after hitting."

speedy = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "speedy",
    pg.Surface((15, 15)),
    (255, 0, 0),  # Red
    100,
    10,
    3,
    0.3,
    knockback=15,
)
"Speedy enemies have less health but move faster and have stronger knockback. The damage they dealt is the same as regular enemies, but they can hit more often due to their speed and knockback can help them escape after hitting the player."

tanky = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "tanky",
    pg.Surface((25, 25)),
    (255, 165, 0),  # Orange
    200,
    20,
    2,
    0.2,
    knockback=5,
)
"Tanky enemies have more health and deal more damage but move slower and have weaker knockback. They are more dangerous than regular enemies due to their higher damage and health, but their slower speed and weaker knockback make them easier to manage and keep at a distance."

fortress = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "fortress",
    pg.Surface((30, 30)),
    (220, 20, 60),  # Crimson
    500,
    50,
    2,
    0.05,
    knockback=0,
)
fortress.shoots = True
"Fortress enemies are the toughest and most dangerous type. They have very high health and deal significant damage, but they move very slowly and have no knockback. They can be a major threat if not dealt with quickly, but their slow speed allows players to strategize and find ways to avoid or eliminate them."

rock = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "rock",
    pg.Surface((23, 23)),
    (128, 128, 128),  # Gray
    500,
    0,
    0,
    0.8,
    knockback=0,
)
rock.movable = False
rock.collidable = True
"Rock enemies are indestructible obstacles that don't deal damage but can block the player's movement and line of sight. They have high health to ensure they can't be destroyed, and they don't move or have knockback. They can create interesting terrain and strategic challenges for the player to navigate around."

mountain = Enemy(
    rd.randint(0, 780),
    rd.randint(0, 560),
    "mountain",
    pg.Surface((31, 31)),
    (139, 69, 19),  # Brown
    1000,
    0,
    0,
    0.7,
    knockback=0,
)
mountain.movable = False
mountain.collidable = True
"Mountain enemies are even larger and more indestructible than rock enemies. They serve as massive obstacles that can significantly alter the battlefield. With extremely high health and no damage or movement, they create permanent barriers that players must navigate around, adding a layer of strategic depth to the game."

variants = [regular, speedy, tanky, fortress, rock, mountain]
