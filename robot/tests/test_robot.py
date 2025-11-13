import unittest
from robot.src.robot_control.robot import Robot

class TestRobot(unittest.TestCase):
    def test_robot_moves(self):
        robot = Robot()
        robot.forward()
        robot.backward()
        robot.left()
        robot.right()

if __name__ == '__main__':
    unittest.main()
