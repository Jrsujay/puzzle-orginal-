from direct.gui.DirectGui import OnscreenText
from direct.task import Task
import random
import time

class MemoryPuzzle:
    def __init__(self, game, on_complete):
        self.game = game
        self.on_complete = on_complete
        self.sequence = []
        self.player_input = []
        self.round = 1   # starting round
        self.colors = [
            (1, 0, 0, 1),   # red
            (0, 1, 0, 1),   # green
            (0, 0, 1, 1),   # blue
            (1, 1, 0, 1)    # yellow
        ]
        self.setup_scene()

    # ---------------------------------------
    # SETUP
    # ---------------------------------------
    def setup_scene(self):
        self.text = OnscreenText(
            text="🧠 Memory Puzzle: Watch the color sequence!",
            pos=(0, 0.8),
            scale=0.07
        )

        self.cube = self.game.loader.loadModel("models/cube.egg")
        self.cube.reparentTo(self.game.render)
        self.cube.setPos(0, 10, 0)

        self.show_sequence()

    # ---------------------------------------
    # SHOW SEQUENCE
    # ---------------------------------------
    def show_sequence(self):
        self.player_input.clear()
        self.sequence = [random.choice(self.colors) for _ in range(self.round)]
        self.index = 0

        self.text.setText(f"Round {self.round}: Memorize the sequence!")
        self.cube.setColorScale(1, 1, 1, 1)

        self.game.taskMgr.doMethodLater(1, self.flash_next, 'flashNext')

    # Flash colors one by one
    def flash_next(self, task):
        if self.index < len(self.sequence):
            self.cube.setColorScale(*self.sequence[self.index])
            self.index += 1
            return task.again  # continue flashing
        else:
            # End flashing, reset cube
            self.cube.setColorScale(1, 1, 1, 1)
            self.text.setText("Now repeat the sequence! (Click the cube)")
            self.game.accept("mouse1", self.register_click)
            return task.done

    # ---------------------------------------
    # PLAYER REPEAT INPUT
    # ---------------------------------------
    def register_click(self):
        # Decide which color player clicked
        # (Each click cycles through cube colors)
        click_color = self.colors[len(self.player_input) % len(self.colors)]

        self.cube.setColorScale(*click_color)
        self.player_input.append(click_color)

        # If finished entering color sequence
        if len(self.player_input) == len(self.sequence):
            if self.player_input == self.sequence:
                # Correct
                self.text.setText("✅ Correct Sequence!")
                self.round += 1
                self.game.ignore("mouse1")
                self.game.taskMgr.doMethodLater(1, self.next_round, 'nextRound')
            else:
                # Wrong
                self.text.setText("❌ Wrong! Try again.")
                self.player_input.clear()
                self.game.ignore("mouse1")
                self.game.taskMgr.doMethodLater(1, self.show_sequence, 'retry')

    # ---------------------------------------
    # NEXT ROUND
    # ---------------------------------------
    def next_round(self, task):
        if self.round > 3:  # win condition
            self.text.setText("🎉 Memory Puzzle Solved!")
            self.game.ignore("mouse1")
            self.on_complete(150)
            return task.done

        self.show_sequence()
        return task.done

    # ---------------------------------------
    # CLEANUP (optional but recommended)
    # ---------------------------------------
    def cleanup(self):
        self.game.ignore("mouse1")
        self.text.destroy()
        self.cube.removeNode()
