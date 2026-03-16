from pydobot import Dobot
import serial.tools.list_ports
import time
import keyboard

POSES = {
    '2': (322.3, 4.4, -30.5, 0.7),
    '3': (261, 16.9, 118.3, 3.7),  # SAFE AIR
    '4': (186.6, 214.8, -32, 49),
}

HOME = (200, 0, 100, 0)

GRIP_ACTION = {
    '2': True,
    '4': False
}

SAFE_POSE = '3'
last_pose = None

def find_port():
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        if "ACM" in p.device or "USB" in p.device:
            return p.device
    return None

def move(device, key):
    global last_pose

    if last_pose and key != SAFE_POSE:
        print("Routing via safe pose")
        device.move_to(*POSES[SAFE_POSE])
        time.sleep(1)

    print(f"Moving to pose {key}")
    device.move_to(*POSES[key])

    if key in GRIP_ACTION:
        device.grip(GRIP_ACTION[key])

    last_pose = key
    time.sleep(1)

def main():
    port = find_port()

    if port is None:
        print("❌ Dobot not found!")
        return

    device = Dobot(port)

    print("\nControls:")
    print("↑ Arrow → Pose 2")
    print("↓ Arrow → Pose 4")
    print("H → Home")
    print("O → Open")
    print("C → Close")
    print("Q → Quit\n")

    while True:

        if keyboard.is_pressed('up'):
            move(device, '2')
            time.sleep(0.5)

        if keyboard.is_pressed('down'):
            move(device, '4')
            time.sleep(0.5)

        if keyboard.is_pressed('h'):
            print("Going home")
            device.move_to(*HOME)
            time.sleep(1)

        if keyboard.is_pressed('o'):
            device.grip(False)
            print("Gripper open")
            time.sleep(0.5)

        if keyboard.is_pressed('c'):
            device.grip(True)
            print("Gripper close")
            time.sleep(0.5)

        if keyboard.is_pressed('q'):
            break

    device.close()

if __name__ == "__main__":
    main()
