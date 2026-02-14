"""
Pipe module for obstacle generation and movement.
"""
# pylint: disable=invalid-name

import pygame as pg
import random


class Pipe:
    """Represents a pair of pipes."""

    def __init__(self, scale_factor, move_speed):
        self.scale_factor = scale_factor
        self.move_speed = move_speed

        self.pipe_down_img = pg.transform.scale_by(
            pg.image.load("assets/pipedown.png").convert_alpha(),
            scale_factor
        )
        self.pipe_up_img = pg.transform.scale_by(
            pg.image.load("assets/pipeup.png").convert_alpha(),
            scale_factor
        )

        self.screen_width = 1804
        self.screen_height = 1018
        self.gap = 300

        min_height = 150
        max_height = self.screen_height - self.gap - 200
        self.top_height = random.randint(min_height, max_height)

        self.rect_up = self.pipe_up_img.get_rect()
        self.rect_up.x = self.screen_width
        self.rect_up.bottom = self.top_height

        self.rect_down = self.pipe_down_img.get_rect()
        self.rect_down.x = self.screen_width
        self.rect_down.y = self.top_height + self.gap

        self.passed = False

    def update(self, dt):
        movement = int(self.move_speed * dt)
        self.rect_up.x -= movement
        self.rect_down.x -= movement

    def drawPipe(self, win):
        win.blit(self.pipe_up_img, self.rect_up)
        win.blit(self.pipe_down_img, self.rect_down)
