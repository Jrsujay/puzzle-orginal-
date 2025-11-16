from direct.gui.DirectGui import OnscreenText

class ColorPuzzle:
    def __init__(self, game, on_complete):
        self.game = game
        self.on_complete = on_complete
        self.create_scene()

    def create_scene(self):
        self.text = OnscreenText(
            text="Color Match Puzzle: Click the cube 3 times!",
            pos=(0, 0.8),
            scale=0.07
        )

        self.cube = self.game.loader.loadModel("models/cube.egg")
        self.cube.reparentTo(self.game.render)
        self.cube.setPos(0, 10, 0)
        self.cube.setColorScale(1, 0, 0, 1)

        self.clicks = 0
        self.game.accept("mouse1", self.change_color)

    def change_color(self):
        self.clicks += 1
        colors = [(1,0,0,1), (0,1,0,1), (0,0,1,1)]
        self.cube.setColorScale(*colors[self.clicks % 3])

        if self.clicks == 3:
            self.text.setText("✅ Puzzle Solved!")
            self.on_complete(100)
