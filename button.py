from time import ticks_ms, ticks_diff
from machine import Pin

class ButtonState:
    IDLE = 0
    PRESSED = 1
    HELD = 2


class Button:
    instances = []
    DEBOUNCE_INTERVAL = 30 # milliseconds
    HOLD_INTERVAL = 1000 # milliseconds

    def __init__(self, pin, callback=None, hold_callback=None, args=(), pull=Pin.PULL_UP):
        self.pin = Pin(pin, Pin.IN, pull)
        self.state = ButtonState.IDLE
        self.is_enabled = True
        self.time_pressed = 0
        self.callback = callback
        self.hold_callback = hold_callback
        self.args = args
        self.partner = None
        self.suppressed = False
        Button.instances.append(self)

    def set_partner(self, partner):
        self.partner = partner

    def is_pressed(self):
        return not self.pin.value()

    def suppress(self):
        """Swallow the click/hold of the current press (used by button combos)."""
        self.suppressed = True

    def compute(self):
        if not self.is_enabled:
            return

        pressed = self.is_pressed()

        if self.state == ButtonState.IDLE:
            if pressed:
                self.state = ButtonState.PRESSED
                self.time_pressed = ticks_ms()
                self.suppressed = False

        elif self.state == ButtonState.PRESSED:
            elapsed = ticks_diff(ticks_ms(), self.time_pressed)
            if not pressed:
                self.state = ButtonState.IDLE
                # Pulses shorter than the debounce interval are contact bounce, not a click
                if elapsed >= self.DEBOUNCE_INTERVAL and not self.suppressed and self.callback:
                    self.callback(*self.args)
            elif elapsed >= self.HOLD_INTERVAL:
                # While the partner is pressed this may become a combo, so don't fire the hold
                if not self.suppressed and not (self.partner and self.partner.is_pressed()):
                    self.state = ButtonState.HELD
                    if self.hold_callback:
                        self.hold_callback(*self.args)

        elif self.state == ButtonState.HELD:
            if not pressed:
                self.state = ButtonState.IDLE

    def set_enabled(self, enabled: bool):
        self.is_enabled = enabled

    @classmethod
    def update_all(cls):
        for button in cls.instances:
            button.compute()
