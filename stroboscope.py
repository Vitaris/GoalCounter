from graphics import WHITE


class Stroboscope:
    """White strobe with 100 % brightness flashes. Button 0 flashes faster, button 1 slower."""
    FLASH_FRAMES = 1    # Flash length: 1 frame = 20 ms at 50 FPS
    DEFAULT_PERIOD = 5  # Frames per flash cycle: 5 * 20 ms = 100 ms -> 10 Hz
    MIN_PERIOD = 2      # 25 Hz
    MAX_PERIOD = 50     # 1 Hz

    def __init__(self):
        self.period = self.DEFAULT_PERIOD
        self.frame = 0

    def enter(self, display):
        display.fill_all(WHITE)
        self.frame = 0

    def on_click(self, button):
        if button == 0:
            self.period = max(self.MIN_PERIOD, self.period - 1)
        else:
            self.period = min(self.MAX_PERIOD, self.period + 1)

    def on_hold(self, button):
        pass

    def update(self, display):
        if self.frame == 0:
            display.change_brightness(1.0)
            display.show()
        elif self.frame == self.FLASH_FRAMES:
            display.change_brightness(0.0)
            display.show()
        self.frame = (self.frame + 1) % self.period
