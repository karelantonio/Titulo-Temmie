import raylib as rl

from core.utils import Game

class MainGame(Game):
    def loop(self):
        rl.BeginDrawing()
        rl.ClearBackground(rl.WHITE)

        w, h = rl.GetScreenWidth(), rl.GetScreenHeight()
        rl.DrawText("Hello Mundo".encode("utf-8"), w//2, h//2, 24, rl.BLACK)
        
        rl.EndDrawing()

def run():
    MainGame().launch(600, 400, "Titulo Weekee")

