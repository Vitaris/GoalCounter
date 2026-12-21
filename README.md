# Universal Goal Counter
![Project Image](https://github.com/Vitaris/GoalCounter/blob/main/CAD%20models/Goal_Meter.jpg)
(Button debouncing by micropython library: https://github.com/jmcclin2/updebouncein)

## Overview
The Universal Goal Counter is a fun and interactive device designed for kids playing ball games to keep track of scores effortlessly. Powered by MicroPython and leveraging the capabilities of Raspberry Pi RP2040 microcontroller, this battery-operated device features two 8x8 WS2812B matrixes for displaying digits, ensuring clear visibility even in outdoor settings. The sleek 3D-printed enclosure houses all the components, and all the necessary models are available for easy printing.

## Controls
Each button sits below one matrix.

| Mode | Button below left matrix | Button below right matrix |
|------|-------------------|--------------------|
| **1 – Goal counter** (default) | click: +1 goal, hold 1 s: −1 goal | click: +1 goal, hold 1 s: −1 goal |
| **2 – Party lights** | click: faster pulse | click: slower pulse |
| **3 – Police lights** (left red, right blue double flashes) | – | – |
| **4 – Stroboscope** (white, 100 % brightness flashes, 1–25 Hz) | click: faster | click: slower |
| **5 – Lamp** (white light) | click: brighter | click: dimmer |
| **Menu** | click: next option | click: select option |

Hold **both** buttons for 3 seconds in any mode to open the menu. The menu shows the option number on the left matrix and starts at the current mode. Scores are kept while switching modes.

New modes can be added in `main.py` (`App.modes`). Each mode implements `enter`, `on_click`, `on_hold`, and `update`.

## Hardware Requirements
- Raspberry Pi RP2040 microcontroller
- Two 8x8 WS2812B matrixes
- 3D-printed enclosure (models provided)
