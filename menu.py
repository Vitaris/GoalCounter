from graphics import CYAN, BLACK


class Menu:
    """Mode selector: one matrix shows the option number, the button below it cycles
    through options and the other button confirms the selection."""
    BRIGHTNESS = 0.2
    COLOR = CYAN
    NUMBER_OFFSET = 0 # Matrix showing the option number; its button cycles options
    SELECT_OFFSET = 1

    def __init__(self, options, on_select):
        self.options = options
        self.on_select = on_select
        self.index = 0
        self.dirty = True

    def open(self, index=0):
        self.index = index

    def enter(self, display):
        display.change_brightness(self.BRIGHTNESS)
        self.dirty = True

    def on_click(self, button):
        if button == self.NUMBER_OFFSET:
            self.index = (self.index + 1) % len(self.options)
            self.dirty = True
        else:
            self.on_select(self.options[self.index])

    def on_hold(self, button):
        pass

    def update(self, display):
        if not self.dirty:
            return
        self.dirty = False
        display.show_number(self.index + 1, offset=self.NUMBER_OFFSET, color=self.COLOR)
        display.fill(BLACK, offset=self.SELECT_OFFSET)
        display.show()
