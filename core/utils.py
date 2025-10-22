from abc import ABC, abstractmethod
import raylib as rl
from typing import List


class Screen(ABC):
    @abstractmethod
    def enter(self, game: "Game"):
        pass

    @abstractmethod
    def loop(self, game: "Game"):
        pass

    @abstractmethod
    def exit(self, game: "Game"):
        pass


class Game:
    def __init__(self):
        self.screenl: List[Screen] = []

    def switch_screen(self, newscr: Screen):
        if len(self.screenl)>0:
            self.screenl[-1] = newscr
        else:
            self.screenl.append(newscr)

    def push_screen(self, newscr: Screen):
        self.screenl.append(newscr)

    def pop_screen(self):
        self.screenl.pop()

    def enter(self):
        if len(self.screenl)>0:
            self.screenl[-1].enter(self)

    def loop(self):
        if len(self.screenl)>0:
            self.screenl[-1].loop(self)

    def exit(self):
        if len(self.screenl)>0:
            self.screenl[-1].exit(self)

    def launch(self, width:int, height:int, title:str):
        rl.InitWindow(width, height, title.encode(encoding="utf-8"))
        self.enter()
        while not rl.WindowShouldClose():
            self.loop()
        self.exit()
        rl.CloseWindow()
