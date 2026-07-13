"main.py - The main entry point of the game. This file initializes the game, sets up the main game loop, and handles events, player movement, enemy spawning, collision detection, and rendering. It serves as the central hub that brings together all the components of the game, including the player, enemies, items, and shop."

import pygame as pg
from config import (
    I_FRAME_DURATION,
    MAX_ENEMIES,
    WIDTH,
    HEIGHT,
    FPS,
    ENEMY_SPAWN_RATE,
    TEMP_MOUSE_DAMAGE,
)
import Player as plr
import Enemies as enm
import Items as itm
import Shop as shp
import sys
import random as rd

# Initialize Pygame
pg.init()

# Set up the display
screen = pg.display.set_mode((WIDTH, HEIGHT))
title = "Endless Battlefield"
pg.display.set_caption(title)

# Create game objects
player: plr.Player = plr.Player()
enemies: list[enm.Enemy] = []


# Main game loop
def main():
    clk = pg.time.Clock()
    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                print("Quitting game...")
                running = False

        old_x, old_y = (
            player.rect.x,
            player.rect.y,
        )  # Store old position for collision rollback
        # PLR MOVEMENT
        keys = pg.key.get_pressed()
        player.move(keys)

        new_x, new_y = player.rect.x, player.rect.y

        # Resolve collisions axis-by-axis so the player can still move along the
        # other axis when touching a solid obstacle.
        player.rect.x = new_x
        player.rect.y = old_y
        for enemy in enemies:
            if enemy.collidable and player.rect.colliderect(enemy.rect):
                player.rect.x = old_x
                break

        player.rect.y = new_y
        for enemy in enemies:
            if enemy.collidable and player.rect.colliderect(enemy.rect):
                player.rect.y = old_y
                break

        # ENM SPAWNING
        if len(enemies) < MAX_ENEMIES and rd.random() < ENEMY_SPAWN_RATE:
            # new_enemy = rd.choices(
            #     enm.variants, weights=[e.chance for e in enm.variants]
            # )[0]
            # # enemies.append(new_enemy)  # This would add the same enemy instance every time, we need to create a new instance with the same attributes

            # enemies.append(
            #     enm.Enemy(
            #         rd.randint(0, WIDTH + 20),
            #         rd.randint(0, HEIGHT + 20),
            #         new_enemy.variant,
            #         new_enemy.image,
            #         new_enemy.color,
            #         new_enemy.hp,
            #         new_enemy.damage,
            #         new_enemy.speed,
            #         new_enemy.chance,
            #         knockback=new_enemy.knockback,
            #     )
            # )

            # To avoid the issue of adding the same enemy instance every time, we can create a spawn_copy method in the Enemy class that creates a new instance with the same attributes but different position. This way, we can easily spawn new enemies without worrying about shared state between instances.

            template = rd.choices(
                enm.variants, weights=[e.chance for e in enm.variants]
            )[0]

            enemies.append(
                template.spawn_copy(
                    rd.randint(0, WIDTH + 20), rd.randint(0, HEIGHT + 20)
                )
            )

        # MOVE ENM
        for enemy in enemies:
            enemy.move(player.rect.center)

        # ENM SEPRATE COLLISION
        # O(n^2) warning : This is not the most efficient way to handle enemy movement and collision, but it works for a small number of enemies. If performance becomes an issue, consider implementing spatial partitioning or other optimization techniques to reduce the number of collision checks.
        # If it works, don't touch it. Unless you have a better idea.
        for enemy in enemies:
            enemy.separate_from_enemies(enemies)

        # TEMP DAMAGE ENEMIES
        # When there are no weapons in Items.py, this is a temporary way to kill them
        # To remove the crowd. Could be also a weapon.

        # Click them.
        for enemy in enemies:
            if event.type == pg.MOUSEBUTTONDOWN and enemy.rect.collidepoint(event.pos):
                enemy.hp -= TEMP_MOUSE_DAMAGE
                print(f"Clicked enemy {enemy.variant}, HP left: {enemy.hp}")
                if enemy.hp <= 0:
                    enemies.remove(enemy)

        # PLR COLLISION
        for enemy in enemies[:]:
            if player.check_collision(enemy):

                if not player.invulnerable:

                    player.take_damage(enemy)
                    # player.apply_knockback(enemy)

                    player.invulnerable = True
                    player.invulnerable_timer = I_FRAME_DURATION

                    if player.health <= 0:
                        print("Game Over!")
                        running = False

        # UPDATE I-TIMER
        if player.invulnerable:
            player.invulnerable_timer -= 1
            # DEBUG :
            # print(f"Player is invulnerable. Timer: {player.invulnerable_timer}")
            if player.invulnerable_timer <= 0:
                player.invulnerable = False

        # DRAW

        # Screen
        screen.fill((0, 0, 0))  # Clear the screen with black background

        # Draw player and enemies
        player.draw(screen)
        for enemy in enemies:
            enemy.draw(screen)

        # Draw UI elements
        health_bar_width = 200
        pg.draw.rect(
            screen, (255, 0, 0), (10, 10, health_bar_width, 20), 2
        )  # Red health bar
        pg.draw.rect(
            screen,
            (0, 255, 0),
            (10, 10, health_bar_width * (player.health / player.max_health), 20),
        )  # Green health bar

        pg.display.flip()  # Update the display
        clk.tick(FPS)

    pg.quit()
    sys.exit()


if __name__ == "__main__":
    main()
