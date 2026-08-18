from evdev import InputDevice, ecodes, AbsInfo, UInput

DEVICE = "/dev/input/event4"
MIN_AXIS = -32768
MAX_AXIS = 32767

dev = InputDevice(DEVICE)

# ============================================================
# ABS_X  = Roll
# ABS_Y  = Pitch
# ABS_Z  = Throttle
# ABS_RZ = Yaw
# ============================================================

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
            ecodes.ABS_Z,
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
ui = UInput(
    capabilities,
    name = "Flipper Zero Virtual Joystick",
    vendor = 0x1209,
    product = 0xF120,
)

print("---------------------------Flipper connected-------------------------")
print("Device: ", dev.name)
print("---------------------------------------------------------------------")
print()
print("Normal:")
print("  UP/DOWN    = Pitch")
print("  LEFT/RIGHT = Roll")
print()
print("Hold OK:")
print("  OK + UP/DOWN    = Throttle")
print("  OK + LEFT/RIGHT = Yaw")
print()
print("Press Ctrl+C to exit")
print()

roll = 0
pitch = 0
yaw = 0
throttle = 0
modifier = False


ui.write(ecodes.EV_ABS,ecodes.ABS_X, roll)
ui.write(ecodes.EV_ABS,ecodes.ABS_Y, pitch)
ui.write(ecodes.EV_ABS,ecodes.ABS_Z, throttle)
ui.write(ecodes.EV_ABS,ecodes.ABS_RZ, yaw)
ui.syn()


for event in dev.read_loop():
    if event.type != ecodes.EV_KEY:
        continue

    if event.code == ecodes.KEY_SPACE:
        if event.value == 1:
            modifier = True
            print("Modifier On")
        elif event.value == 0:
            modifier = False
            print("Modifier Off")
        continue
    

    

    # Value = 1: Press
    # Value = 0: Release
    # Value = 2: Hold

    elif event.code == ecodes.KEY_UP:
        if modifier:
            if event.value == 1:
                throttle = 32767
                print("Throttle MAX")
            elif event.value == 0:
                throttle = 0
                print("THROTTLE CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_Z, throttle)

        else:
            if event.value == 1:
                pitch = -32767
                print("PITCH FORWARD")
            elif event.value == 0:
                pitch = 0
                print("PITCH CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_Y, pitch)

        ui.syn()

    elif event.code == ecodes.KEY_DOWN:
        if modifier:
            if event.value == 1:
                throttle = -32767
                print("THROTTLE MIN")
            elif event.value == 0:
                throttle = 0
                print("THROTTLE CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_Z, throttle)    
        else:
            if event.value == 1:
                pitch = 32767
                print("PITCH BACKWARD")
            elif event.value == 0:
                pitch = 0
                print("PITCH CENTER")
    
            ui.write(ecodes.EV_ABS, ecodes.ABS_Y, pitch)
    
        ui.syn()

    elif event.code == ecodes.KEY_LEFT:
        if modifier:
            if event.value == 1:
                yaw = -32767
                print("YAW LEFT")
            elif event.value == 0:
                yaw = 0
                print("YAW CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_RZ, yaw)
        else:
            if event.value == 1:
                roll = -32767
                print("ROLL LEFT")
            elif event.value == 0:
                roll = 0
                print("ROLL CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_X, roll)

        ui.syn()

    elif event.code == ecodes.KEY_RIGHT:
        if modifier:
            if event.value == 1:
                yaw = 32767
                print("YAW RIGHT")
            elif event.value == 0:
                yaw = 0
                print("YAW CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_RZ, yaw)
        else:
            if event.value == 1:
                roll = 32767
                print("ROLL RIGHT")
            elif event.value == 0:
                roll = 0
                print("ROLL CENTER")
            ui.write(ecodes.EV_ABS, ecodes.ABS_X, roll)

        ui.syn()