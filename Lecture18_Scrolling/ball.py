from pico2d import *

import common
import game_world
import game_framework

from random import randint

from state_machine import StateMachine


class Ball:
    def __init__(self):
        self.x = randint(0, common.court.w)
        self.y = randint(0, common.court.h)
        self.image = load_image('ball21x21.png')

    def update(self):
        self.state_machine.update()
        self.x = self.x
        self.y = self.y
        pass

    def draw(self):
        self.image.draw(self.x, self.y)

    def get_bb(self):
        return self.x - 20, self.y - 50, self.x + 20, self.y + 50

    def handle_collision(self, group, other):
        pass

