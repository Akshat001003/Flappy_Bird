"""
Main game module for Flappy Bird.
"""
# pylint: disable=invalid-name, too-many-instance-attributes, missing-function-docstring
# pylint: disable=too-many-branches, too-many-locals, no-member

import pygame as pg
import sys
import time
from bird import Bird
from pipe import Pipe

pg.init()


class Game:
    """Main game controller."""

    def __init__(self):
        self.width = 1804
        self.height = 1018
        self.scale_factor = 1.5

        self.win = pg.display.set_mode((self.width, self.height))
        pg.display.set_caption("Flappy Bird")

        self.clock = pg.time.Clock()
        self.move_speed = 350
        self.font = pg.font.Font("assets/font.ttf", 60)

        self.setUpBgAndGround()
        self.reset()
        self.gameLoop()

    def reset(self):
        self.bird = Bird(self.scale_factor)
        self.pipes = []
        self.pipe_generate_counter = 0
        self.score = 0
        self.game_started = False
        self.game_over = False

        self.ground1_x = 0
        self.ground2_x = self.ground1_rect.width
        self.ground1_rect.x = int(self.ground1_x)
        self.ground2_rect.x = int(self.ground2_x)

    def gameLoop(self):
        last_time = time.time()
        while True:
            new_time = time.time()
            dt = new_time - last_time
            last_time = new_time

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()

                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_RETURN:
                        if self.game_over:
                            self.reset()
                        self.game_started = True

                    if event.key == pg.K_SPACE and self.game_started and not self.game_over:
                        self.bird.flap()

            self.updateEverything(dt)
            self.checkCollisions()
            self.drawEverything()
            pg.display.update()
            self.clock.tick(60)

    def checkCollisions(self):
        if not self.game_started or self.game_over:
            return

        if self.bird.rect.bottom > self.ground1_rect.top:
            self.game_over = True

        for pipe in self.pipes:
            if (self.bird.rect.colliderect(pipe.rect_down) or
                    self.bird.rect.colliderect(pipe.rect_up)):
                self.game_over = True

    def updateEverything(self, dt):
        if self.game_started and not self.game_over:
            self.bird.update(dt)

            self.ground1_x -= self.move_speed * dt
            self.ground2_x -= self.move_speed * dt

            width = self.ground1_rect.width

            if self.ground1_x <= -width:
                self.ground1_x += width * 2
            if self.ground2_x <= -width:
                self.ground2_x += width * 2

            self.ground1_rect.x = int(self.ground1_x)
            self.ground2_rect.x = int(self.ground2_x)

            self.pipe_generate_counter += 1
            if self.pipe_generate_counter > 90:
                self.pipes.append(Pipe(self.scale_factor, self.move_speed))
                self.pipe_generate_counter = 0

            for pipe in self.pipes:
                pipe.update(dt)

                if not pipe.passed and pipe.rect_up.right < self.bird.rect.left:
                    pipe.passed = True
                    self.score += 1

            if self.pipes and self.pipes[0].rect_up.right < 0:
                self.pipes.pop(0)

    def setUpBgAndGround(self):
        self.bg_img = pg.transform.scale_by(
            pg.image.load("assets/bg.png").convert(),
            self.scale_factor
        )
        self.ground1_img = pg.transform.scale_by(
            pg.image.load("assets/ground.png").convert(),
            self.scale_factor
        )
        self.ground2_img = pg.transform.scale_by(
            pg.image.load("assets/ground.png").convert(),
            self.scale_factor
        )

        self.ground1_rect = self.ground1_img.get_rect()
        self.ground2_rect = self.ground2_img.get_rect()

        self.ground1_rect.bottom = self.height
        self.ground2_rect.bottom = self.height

    def drawEverything(self):
        self.win.blit(self.bg_img, (0, 0))

        for pipe in self.pipes:
            pipe.drawPipe(self.win)

        self.win.blit(self.ground1_img, self.ground1_rect)
        self.win.blit(self.ground2_img, self.ground2_rect)
        self.win.blit(self.bird.image, self.bird.rect)

        score_text = self.font.render(str(self.score), True, (255, 255, 255))
        self.win.blit(score_text, (self.width // 2 - 20, 40))

        if not self.game_started:
            text = self.font.render("PRESS ENTER", True, (255, 255, 255))
            self.win.blit(text, (self.width // 2 - 200, self.height // 2))

        if self.game_over:
            over_text = self.font.render("GAME OVER", True, (255, 50, 50))
            restart_text = self.font.render("PRESS ENTER", True, (255, 255, 255))
            self.win.blit(over_text, (self.width // 2 - 220, self.height // 2 - 80))
            self.win.blit(restart_text, (self.width // 2 - 240, self.height // 2 + 10))


Game()
