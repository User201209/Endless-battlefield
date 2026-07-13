"Player.py - Defines the Player class, which represents the player character in the game. It includes attributes for health, speed, and methods for movement, drawing, collision detection, taking damage, and applying knockback effects when hit by enemies."

import pygame as pg
from config import WIDTH, HEIGHT, PLAYER_INIT_SPEED, PLAYER_INIT_HEALTH
import Enemies as enm


class Player:
    def __init__(self):
        self.image = pg.Surface((30, 30), pg.SRCALPHA)
        self.image.fill((0, 0, 0, 0))  # Transparent color for the player
        self.rect = self.image.get_rect()
        pg.draw.rect(
            self.image, (0, 255, 0), self.rect, 2
        )  # Green square for the player
        self.rect.center = (
            WIDTH // 2,
            HEIGHT // 2,
        )  # Start in the middle of the screen
        self.speed = PLAYER_INIT_SPEED  # Later changed by Shop.py
        self.health = PLAYER_INIT_HEALTH
        # Enemies will deal damage to the player, and player can heal by killing them to drop hearts, lifesteal, or by buying health upgrades in the shop. Player can also heal by picking up health items that spawn randomly on the map.
        # Hearts are considered items but won't fill player inventory, they will just heal the player on pickup. Lifesteal is a passive effect that heals the player for a percentage of the damage dealt to enemies, and can be upgraded in the shop. Health upgrades in the shop will increase the player's max health, allowing them to survive longer against tougher enemies as the game progresses.
        self.max_health = PLAYER_INIT_HEALTH  # Store max health for health bar calculations, later upgraded by Shop.py
        self.invulnerable = (
            False  # Flag to indicate if the player is currently invulnerable (i-frames)
        )
        self.invulnerable_timer = 0  # Timer to track the duration of invulnerability

    def move(self, keys):
        if keys[pg.K_LEFT] or keys[pg.K_a]:
            self.rect.x -= self.speed
        if keys[pg.K_RIGHT] or keys[pg.K_d]:
            self.rect.x += self.speed
        if keys[pg.K_UP] or keys[pg.K_w]:
            self.rect.y -= self.speed
        if keys[pg.K_DOWN] or keys[pg.K_s]:
            self.rect.y += self.speed

        # Keep the player within the screen bounds
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def check_collision(self, enemy: enm.Enemy):
        return self.rect.colliderect(enemy.rect)

    def take_damage(self, enemy: enm.Enemy):
        self.health -= enemy.damage

    def apply_knockback(self, enemy: enm.Enemy):
        # Knockback effect
        if self.rect.centerx < enemy.rect.centerx:  # Enemy is to the right
            self.rect.x -= enemy.knockback
        else:  # Enemy is to the left
            self.rect.x += enemy.knockback
        if self.rect.centery < enemy.rect.centery:  # Enemy is below
            self.rect.y -= enemy.knockback
        else:  # Enemy is above
            self.rect.y += enemy.knockback

        # Ensure player stays within bounds after knockback
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))
