import arcade
from constants import *


class Paddle(arcade.SpriteSolidColor):
    def __init__(self):

        super().__init__(width=100, height=20, color=arcade.color.PURPLE)

        self.center_x = SCREEN_WIDTH / 2
        self.center_y = 50

        self.speed = 7

    def move_left(self):
        self.change_x = -self.speed

    def move_right(self):
        self.change_x = self.speed

    def stop(self):
        self.change_x = 0

    def update(self, delta_time=1 / 60):
        super().update()

        if self.left < 0:
            self.left = 0

        if self.right > SCREEN_WIDTH:
            self.right = SCREEN_WIDTH

class Ball(arcade.SpriteCircle):
    def __init__(self):
        super().__init__(radius=12, color=arcade.color.WHITE)
        self.center_x = SCREEN_WIDTH / 2
        self.center_y = 80
        self.change_x = 4
        self.change_y = 4

    def bounce(self):
        self.change_y = -self.change_y

    def update(self, delta_time=1/60):
        super().update()

        if self.left < 0:
            self.left = 0
            self.change_x = abs(self.change_x)

        if self.right > SCREEN_WIDTH:
            self.right = SCREEN_WIDTH
            self.change_x = -abs(self.change_x)

        if self.top > SCREEN_HEIGHT:
            self.top = SCREEN_HEIGHT
            self.change_y = -abs(self.change_y)

    def check_paddle_collision(self, paddle):
        if arcade.check_for_collision(self, paddle) and self.change_y < 0:
            self.bottom = paddle.top
            self.change_y = abs(self.change_y)

    def is_out_of_bottom(self):
        return self.top < 0