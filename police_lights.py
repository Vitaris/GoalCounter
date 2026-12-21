from graphics import RED, BLUE, BLACK


class PoliceLights:
    """Police light bar: left matrix double-flashes red, then right matrix double-flashes blue."""
    BRIGHTNESS = 1.0
    # Durations in frames (20 ms each at 50 FPS)
    FLASH_FRAMES = 3
    GAP_FRAMES = 2
    PAUSE_FRAMES = 4

    def __init__(self):
        on, gap, pause = self.FLASH_FRAMES, self.GAP_FRAMES, self.PAUSE_FRAMES
        # (left color, right color, frames)
        self.pattern = (
            (RED, BLACK, on), (BLACK, BLACK, gap), (RED, BLACK, on), (BLACK, BLACK, pause),
            (BLACK, BLUE, on), (BLACK, BLACK, gap), (BLACK, BLUE, on), (BLACK, BLACK, pause),
        )
        self.step = -1
        self.frames_left = 0

    def enter(self, display):
        display.change_brightness(self.BRIGHTNESS)
        self.step = -1
        self.frames_left = 0

    def on_click(self, button):
        pass

    def on_hold(self, button):
        pass

    def update(self, display):
        if self.frames_left == 0:
            self.step = (self.step + 1) % len(self.pattern)
            left, right, self.frames_left = self.pattern[self.step]
            display.fill(left, offset=0)
            display.fill(right, offset=1)
            display.show()
        self.frames_left -= 1
