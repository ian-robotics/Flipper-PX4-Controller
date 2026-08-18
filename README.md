# Flipper PX4 Controller

Use a Flipper Zero as a physical controller for the PX4 UAV Gazebo simulator, as a replacement for a Joystick.

The Flipper Zero appears to the host as a USB HID keyboard. Its directional pad buttons are read with Linux `evdev` and translated into a virtual joystick (created with `uinput`), so the simulator still sees a standard 4-axis (Roll / Pitch / Throttle / Yaw) joystick at `/dev/input/js0`.

## Current Architecture

```
Flipper Zero ──(USB HID keyboard)──▶ /dev/input/eventX
                                          │
                                    python-evdev
                                          │
                                          ▼
                          scripts/flipper_keys.py (event loop)
                                          │
                    press / hold / release + OK modifier
                                          ▼
                     uinput virtual joystick (4 axes + 2 buttons)
                                          │
                                          ▼
                                    /dev/input/js0
                                          │
                                      Joystick
                                          ▼
                    PX4 / QGroundControl / Gazebo (PX4 SITL)
```

## Current Progress

- [x] Make Flipper Zero recognized as a USB HID keyboard
- [x] Read Flipper directional buttons using Linux evdev
- [x] Detect PRESS, HOLD, RELEASE events
- [x] Create virtual joystick using uinput
- [x] Expose `/dev/input/js0`
- [x] Connect to QGC
- [x] Add yaw and throttle controls (via OK modifier)
- [ ] Add wireless control

## Control Mapping

| Flipper input                | Action            | Axis    |
| ---------------------------- | ----------------- | ------- |
| UP / DOWN                    | Pitch             | `ABS_Y` |
| LEFT / RIGHT                 | Roll              | `ABS_X` |
| HOLD OK + UP / DOWN          | Throttle          | `ABS_Z` |
| HOLD OK + LEFT / RIGHT       | Yaw               | `ABS_RZ` |

Axes are binary (deflected to ±32767 while held, centered on release). `OK` (mapped to `KEY_SPACE`) acts as a modifier to switch between flight controls.

## Requirements

- Ubuntu 20.04 (tested) or similar Linux distribution
- Python 3.8+, with `python-evdev`
- `uinput` kernel module loaded (the `uinput` device should exist at `/dev/uinput`)
- Flipper Zero connected in **USB keyboard mode** (run the **USB Remote > Keynote** app, which presents the Flipper as a HID keyboard) so it is seen as a HID keyboard
- `joystick` package for `jstest`
- PX4 SITL + Gazebo and/or QGroundControl

## Installation

```bash
pip install evdev

# Verify the uinput kernel module is available
ls /dev/uinput        # if missing: sudo modprobe uinput

# Verify write access to /dev/uinput and /dev/input/eventX
sudo usermod -aG input $USER   # then re-login
```

## Usage

### 1. Find the Flipper Zero event device

The event number depends on USB enumeration order. With the Flipper Zero connected:

```bash
cat /proc/bus/input/devices
```

or

```bash
for d in /sys/class/input/event*/device/name; do printf "%s: %s\n" "$d" "$(cat $d)"; done
```

Look for an entry like `Flipper Zero` / `Flipper Keyboard`. Then update `DEVICE` in `scripts/flipper_keys.py` to that path (e.g. `/dev/input/event4`).

> The device path is currently hardcoded. A future improvement is auto-detection by device name.

### 2. Run the controller

```bash
sudo python3 scripts/flipper_keys.py
```

Expected output:

```
---------------------------Flipper connected-------------------------
Device:  Flipper Zero
---------------------------------------------------------------------

Normal:
  UP/DOWN    = Pitch
  LEFT/RIGHT = Roll

Hold OK:
  OK + UP/DOWN    = Throttle
  OK + LEFT/RIGHT = Yaw

Press Ctrl+C to exit
```

A virtual joystick named `Flipper Zero Virtual Joystick` is now available at `/dev/input/js0`.

### 3. Verify with jstest

Before launching Gazebo, confirm the virtual joystick is registered and check its axes (needs `jstest-gtk` / `joystick` package):

```bash
sudo apt install joystick        # provides jstest
jstest /dev/input/js0
```

Press the Flipper keys while watching the test window:

- `X` (Roll) and `Y` (Pitch) deflect in Normal mode
- Hold `OK`, then `Z` (Throttle) and `RZ` (Yaw) deflect
- Buttons 0 and 1 show `on` when `OK` is pressed

Exit with `Ctrl+C`. If `jstest` shows no movement, check the event device path in `scripts/flipper_keys.py`.

### 4. Connect to the Simulator

- In PX4 SITL, launch the simulator as usual (e.g. `make px4_sitl gazebo-classic`); set up the joystick in QGroundControl (Comm Link → Joystick).
- If the virtual joystick is not detected, verify it is loaded:

```bash
cat /proc/bus/input/devices | grep -A5 "Virtual Joystick"   # uinput
ls /dev/input/js*
```

### 5. Debugging key events

To inspect raw Flipper keys and verify PRESS / HOLD / RELEASE detection:

```bash
sudo python3 scripts/flipper_keys_v0.py   # update DEVICE first
```

## Notes for ROS Noetic + PX4 SITL

The `.vscode/settings.json` sets `"ROS2.distro": "noetic"` for this project.

## Tested Environment

- Flipper Zero firmware: **mntm-009[23-01-2025]**
- Flipper Zero app: **Apps > USB > USB Remote > Keynote**

## Roadmap

- [ ] Auto-detect the Flipper Zero event device (remove hardcoded `DEVICE`)
- [ ] QGC Joystick setup notes (Comm Link → Joystick)
- [ ] Wireless control via BLE

## Known Issues

- Virtual joystick runs in an infinite loop and needs privilege (`sudo`) to access `/dev/input/eventX`
- Hardware mapping may vary if `eventX` changes after reboot