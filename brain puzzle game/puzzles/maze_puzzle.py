from direct.gui.DirectGui import OnscreenText
from panda3d.core import Vec3

class MazePuzzle:
    def __init__(self, game, on_complete):
        self.game = game
        self.on_complete = on_complete
        self.text = OnscreenText(
            text="🌀 Maze Puzzle: Reach the glowing cube!",
            pos=(0, 0.8),
            scale=0.07
        )
        self.setup_maze()

    def setup_maze(self):
        self.room = self.game.loader.loadModel("models/room.egg")
        self.room.reparentTo(self.game.render)
        self.room.setScale(10)
        self.room.setPos(0, 20, -1)

        self.target = self.game.loader.loadModel("models/cube.egg")
        self.target.reparentTo(self.game.render)
        self.target.setColorScale(0, 1, 0, 1)
        self.target.setPos(0, 30, 0)

        self.cam = self.game.camera
        self.cam.setPos(0, 15, 2)

        self.accept_controls()

    def accept_controls(self):
        self.keys = {"w": False, "s": False, "a": False, "d": False}
        for key in self.keys:
            self.game.accept(key, self.update_key, [key, True])
            self.game.accept(key + "-up", self.update_key, [key, False])
        self.game.taskMgr.add(self.move, "maze_move")

    def update_key(self, key, value):
        self.keys[key] = value

    def move(self, task):
        pos = self.cam.getPos()

        if self.keys["w"]: pos.y += 0.2
        if self.keys["s"]: pos.y -= 0.2
        if self.keys["a"]: pos.x -= 0.2
        if self.keys["d"]: pos.x += 0.2

        self.cam.setPos(pos)

        if (pos - self.target.getPos()).length() < 1.5:
            self.text.setText("🎯 Maze Completed!")
            self.on_complete(200)
            return task.done

        return task.cont
