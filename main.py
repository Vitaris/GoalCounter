from time import ticks_ms, ticks_diff, ticks_add, sleep_ms
from button import Button
from button_virtual import ButtonVirtual
from ws2812_matrix import ws2812_matrix
from goal_counter import GoalCounter
from party_lights import PartyLights
from police_lights import PoliceLights
from stroboscope import Stroboscope
from lamp import Lamp
from menu import Menu

LED_PIN = 28
MATRIXES_COUNT = 2
BUTTON_0_PIN = 1  # Below matrix 0
BUTTON_1_PIN = 14 # Below matrix 1
FRAME_MS = 20     # 50 FPS
POLL_MS = 5       # Button polling interval


class App:
    def __init__(self):
        self.display = ws2812_matrix(LED_PIN, matrixes_count=MATRIXES_COUNT)
        # Menu option N selects modes[N - 1]; the first one is the default
        self.modes = (GoalCounter(), PartyLights(), PoliceLights(), Stroboscope(), Lamp())
        self.menu = Menu(self.modes, self.set_mode)
        self.active_mode = self.modes[0]
        self.mode = self.active_mode

        button0 = Button(BUTTON_0_PIN, self.on_click, self.on_hold, args=(0,))
        button1 = Button(BUTTON_1_PIN, self.on_click, self.on_hold, args=(1,))
        ButtonVirtual(button0, button1, self.open_menu)

        self.mode.enter(self.display)

    def set_mode(self, mode):
        self.active_mode = mode
        self.mode = mode
        mode.enter(self.display)

    def open_menu(self):
        self.menu.open(self.modes.index(self.active_mode))
        self.mode = self.menu
        self.menu.enter(self.display)

    def on_click(self, button):
        self.mode.on_click(button)

    def on_hold(self, button):
        self.mode.on_hold(button)

    def run(self):
        next_frame = ticks_ms()
        while True:
            Button.update_all()
            ButtonVirtual.update_all()

            now = ticks_ms()
            if ticks_diff(now, next_frame) >= 0:
                self.mode.update(self.display)
                next_frame = ticks_add(next_frame, FRAME_MS)
                # Don't try to catch up on missed frames
                if ticks_diff(now, next_frame) >= 0:
                    next_frame = ticks_add(now, FRAME_MS)

            sleep_ms(POLL_MS)


if __name__ == "__main__":
    App().run()
