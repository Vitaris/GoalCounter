from graphics import WHITE, BLACK


class GoalCounter:
    """Default mode: click adds a goal, hold removes one. Each button controls the matrix above it."""
    BRIGHTNESS = 0.2

    def __init__(self, color=WHITE, background_color=BLACK):
        self.color = color
        self.background_color = background_color
        self.scores = [0, 0]
        self.dirty = True

    def enter(self, display):
        display.change_brightness(self.BRIGHTNESS)
        self.dirty = True

    def on_click(self, button):
        self.scores[button] = (self.scores[button] + 1) % 100
        self.dirty = True

    def on_hold(self, button):
        self.scores[button] = (self.scores[button] - 1) % 100
        self.dirty = True

    def update(self, display):
        if not self.dirty:
            return
        self.dirty = False
        for offset, score in enumerate(self.scores):
            display.show_number(score, offset=offset, color=self.color, background=self.background_color)
        display.show()
