import random
from graphics import COLORS_LIST, square


class PartyLights:
    """Both matrixes pulse to the beat with random colors. Button 0 speeds up, button 1 slows down."""
    # Pulse starts at top brightness and goes back down to 0.
    # If it starts from 50% brightness to 0%, its distance = 1.5
    # Time for 110 BPM: 60/110 = 0.545s per beat
    # Frames per beat: 0.545s / 0.02s (50FPS) = 27.27 frames
    # Formula: speed = distance / frames = 1.5 / 27.27 = ~0.055
    DEFAULT_SPEED = 0.055
    SPEED_STEP = 0.001
    MAX_SPEED = 0.2
    DIMM = 1.0

    def __init__(self):
        self.speed = self.DEFAULT_SPEED
        self.brightness = 0.0
        self.direction = 1 # 1 = increasing, -1 = decreasing
        self.colors = [0, 0]

    def enter(self, display):
        self.brightness = 0.0
        self.direction = 1
        self._new_colors(display)

    def on_click(self, button):
        if button == 0:
            self.speed = min(self.MAX_SPEED, self.speed + self.SPEED_STEP)
        else:
            self.speed = max(0.0, self.speed - self.SPEED_STEP)

    def on_hold(self, button):
        pass

    def update(self, display):
        self.brightness += self.speed * self.direction
        if self.brightness < 0:
            # When speed is low, start from 0 to turn off initial pulse
            self.brightness = 0.0 if self.speed < 0.02 else 0.5
            self.direction = 1
            self._new_colors(display)
        elif self.brightness > 1:
            self.brightness = 1.0
            self.direction = -1

        display.change_brightness(self.brightness * self.DIMM)
        display.show()

    def _new_colors(self, display):
        for offset in range(len(self.colors)):
            self.colors[offset] = random.choice(COLORS_LIST)
            display.show_symbol(square, offset=offset, color=self.colors[offset])
