from graphics import WHITE


class Lamp:
    """White lamp. Button 0 brightens, button 1 dims."""
    LEVELS = 10         # Brightness steps of 10 %
    DEFAULT_LEVEL = 3

    def __init__(self):
        self.level = self.DEFAULT_LEVEL
        self.dirty = True

    def enter(self, display):
        display.fill_all(WHITE)
        self.dirty = True

    def on_click(self, button):
        if button == 0:
            self.level = min(self.LEVELS, self.level + 1)
        else:
            self.level = max(1, self.level - 1)
        self.dirty = True

    def on_hold(self, button):
        pass

    def update(self, display):
        if not self.dirty:
            return
        self.dirty = False
        display.change_brightness(self.level / self.LEVELS)
        display.show()
