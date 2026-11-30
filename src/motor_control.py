"""Refactored 2026 edition of the recovered KryptoSpy motor-control script."""

import time

MOTOR_PINS = {
    "front_left": 17,
    "front_right": 18,
    "back_left": 22,
    "back_right": 23,
}

# Output patterns recovered from the 2025 script, not verified motor directions.
MOTION_PATTERNS = {
    "w": ((1, 1, 1, 1), 2, "Moving forward"),
    "a": ((0, 1, 0, 1), 1, "Turning left"),
    "d": ((1, 0, 1, 0), 1, "Turning right"),
}


class MotorController:
    def __init__(self, gpio, sleep=time.sleep):
        self.gpio = gpio
        self.sleep = sleep

    def setup(self):
        self.gpio.setmode(self.gpio.BCM)
        for pin in MOTOR_PINS.values():
            self.gpio.setup(pin, self.gpio.OUT, initial=self.gpio.LOW)

    def stop(self):
        for pin in MOTOR_PINS.values():
            self.gpio.output(pin, self.gpio.LOW)

    def move(self, command):
        if command not in MOTION_PATTERNS:
            raise ValueError(f"Unsupported motion command: {command}")
        levels, duration, message = MOTION_PATTERNS[command]
        try:
            for pin, level in zip(MOTOR_PINS.values(), levels):
                self.gpio.output(pin, self.gpio.HIGH if level else self.gpio.LOW)
            print(message)
            self.sleep(duration)
        finally:
            self.stop()


def main():
    import RPi.GPIO as GPIO

    controller = MotorController(GPIO)
    try:
        controller.setup()
        while True:
            command = input("w: forward | a: left | d: right | q: quit > ").strip().lower()
            if command == "q":
                break
            if command == "s":
                print("Reverse disabled: original output pattern matches stop.")
            elif command in MOTION_PATTERNS:
                controller.move(command)
            else:
                print("Invalid command.")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting.")
    finally:
        try:
            controller.stop()
        finally:
            GPIO.cleanup()


if __name__ == "__main__":
    main()
