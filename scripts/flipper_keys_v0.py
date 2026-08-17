from evdev import InputDevice, ecodes

DEVICE = "/dev/input/event20"

dev = InputDevice(DEVICE)
print("---------------------------Flipper connected-------------------------")
print("Device: ", dev.name)
print("Press Flipper buttons...")

for event in dev.read_loop():
    if event.type != ecodes.EV_KEY:
        continue

    key = ecodes.KEY[event.code]

    if event.value == 1:
        state = "PRESS"
    elif event.value == 0:
        state = "RELEASE"
    elif event.value == 2:
        state = "HOLD"
    else:
        continue


    if key in [
        "KEY_UP",
        "KEY_DOWN",
        "KEY_LEFT",
        "KEY_RIGHT",
        "KEY_SPACE",
        "KEY_BACKSPACE",
    ]:
        print(f"{key:15}{state}")