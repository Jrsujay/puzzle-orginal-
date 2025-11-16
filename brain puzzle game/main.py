from direct.showbase.ShowBase import ShowBase
from direct.gui.DirectGui import OnscreenText
from db import create_player, get_player, update_progress

from puzzles.color_puzzle import ColorPuzzle
from puzzles.maze_puzzle import MazePuzzle

class BrainGame(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.disableMouse()

        self.username = "player1"
        create_player(self.username)

        self.score = 0
        self.level = 1

        self.status = OnscreenText(
            text=f"Player: {self.username} | Score: {self.score} | Level: {self.level}",
            pos=(-1.2, 0.9),
            scale=0.05
        )

        self.start_color_puzzle()

    def start_color_puzzle(self):
        self.clear_scene()
        self.puzzle = ColorPuzzle(self, self.puzzle_complete)

    def start_maze_puzzle(self):
        self.clear_scene()
        self.puzzle = MazePuzzle(self, self.puzzle_complete)

    def puzzle_complete(self, reward):
        self.score += reward
        self.level += 1
        update_progress(self.username, self.score, self.level)

        self.status.setText(
            f"Player: {self.username} | Score: {self.score} | Level: {self.level}"
        )

        if self.level == 2:
            self.start_maze_puzzle()
        else:
            OnscreenText(text="🎉 All puzzles completed!", pos=(0, 0), scale=0.08)

    def clear_scene(self):
        for obj in self.render.getChildren():
            obj.removeNode()

game = BrainGame()
game.run()
