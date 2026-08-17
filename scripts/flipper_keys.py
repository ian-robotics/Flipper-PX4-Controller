from evdev import InputDevice, ecodes, AbsInfo, Uinput

DEVICE = "/dev/input/event20"
MIN_AXIS = -32768
MAX_AXIS = 32767
MOVE = 10000

dev = InputDevice(DEVICE)

capabilities = {
    ecodes.EV_ABS:[
        (
            ecodes.ABS_X,
            AbsInfo(
                value = 0,
                min = MIN_AXIS,
                max = MAX_AXIS,
                fuzz = 0,
                flat = 0,
                resolution = 0,
            ),
        ),
        (
            ecodes.ABS_Y,
            AbsInfo(
                value = 0,
                min = MIN_AXIS,
                max = MAX_AXIS,
                fuzz = 0,
                flat = 0,
                resolution = 0,
            ),
        ),
        (
            ecodes.ABS_Y,
            AbsInfo(
                value = 0,
                min = MIN_AXIS,
                max = MAX_AXIS,
                fuzz = 0,
                flat = 0,
                resolution = 0,
            ),
        ),
        (
            ecodes.ABS_RZ,
            AbsInfo(
                value = 0,
                min = MIN_AXIS,
                max = MAX_AXIS,
                fuzz = 0,
                flat = 0,
                resolution = 0,
            ),
        ),
    ],
    ecodes.EV_KEY:[
        ecodes.BTN_0,
        ecodes.BTN_1,
    ],
}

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