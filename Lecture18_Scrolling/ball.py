from pico2d import *

import common
import game_world
import game_framework

from random import randint

from state_machine import StateMachine


class Ball:
    def __init__(self):
        self.x = common.court.w // 2
        self.y = common.court.h // 2
        self.image = load_image('ball21x21.png')

    def update(self):
        pass

    def draw(self):
        sx = self.x - common.court.window_left  # 화면상의 x 위치
        sy = self.y - common.court.window_bottom  # 화면상의 y 위치
        self.image.draw(sx, sy)