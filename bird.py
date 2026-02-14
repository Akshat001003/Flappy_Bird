"""
Bird module handling player physics and animation.
"""
# pylint: disable=invalid-name

import pygame as pg


class Bird(pg.sprite.Sprite):
    """Represents the player bird."""

    def __init__(self, scale_factor):
        super().__init__()

        self.images = [
            pg.transform.scale_by(pg.image.load("assets/birdup.png").convert_alpha(), scale_factor),
            pg.transform.scale_by(pg.image.load("assets/birddown.png").convert_alpha(), scale_factor)
        ]

        self.image_index = 0
        self.image = self.images[self.image_index]
        self.rect = self.image.get_rect(center=(1804 // 4, 1018 // 2))

        self.velocity = 0
        self.gravity = 3500
        self.flap_strength = -1200
        self.anim_time = 0

    def update(self, dt):
        self.velocity += self.gravity * dt
        self.rect.y += int(self.velocity * dt)

        self.anim_time += dt
        if self.anim_time > 0.1:
            self.anim_time = 0
            self.image_index = (self.image_index + 1) % len(self.images)
            self.image = self.images[self.image_index]

    def flap(self):
        self.velocity = self.flap_strength
