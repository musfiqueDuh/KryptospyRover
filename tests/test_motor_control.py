import unittest
from unittest.mock import Mock, call

from src.motor_control import MOTOR_PINS, MotorController


class MotorControllerTests(unittest.TestCase):
    def setUp(self):
        self.gpio = Mock(BCM=11, OUT=0, LOW=0, HIGH=1)
        self.sleep = Mock()
        self.controller = MotorController(self.gpio, self.sleep)

    def test_setup_initializes_low(self):
        self.controller.setup()
        self.gpio.setmode.assert_called_once_with(11)
        self.assertEqual(self.gpio.setup.call_args_list,
                         [call(pin, 0, initial=0) for pin in MOTOR_PINS.values()])

    def test_recovered_patterns_and_timing(self):
        for command, levels, duration in [('w', (1, 1, 1, 1), 2),
                                          ('a', (0, 1, 0, 1), 1),
                                          ('d', (1, 0, 1, 0), 1)]:
            with self.subTest(command=command):
                self.gpio.reset_mock()
                self.sleep.reset_mock()
                self.controller.move(command)
                expected = [call(pin, level) for pin, level in zip(MOTOR_PINS.values(), levels)]
                expected += [call(pin, 0) for pin in MOTOR_PINS.values()]
                self.assertEqual(self.gpio.output.call_args_list, expected)
                self.sleep.assert_called_once_with(duration)

    def test_interrupted_motion_stops(self):
        self.sleep.side_effect = KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            self.controller.move('w')
        self.assertEqual(self.gpio.output.call_args_list[-4:],
                         [call(pin, 0) for pin in MOTOR_PINS.values()])

    def test_reverse_rejected_without_gpio_output(self):
        with self.assertRaises(ValueError):
            self.controller.move('s')
        self.gpio.output.assert_not_called()


if __name__ == '__main__':
    unittest.main()
