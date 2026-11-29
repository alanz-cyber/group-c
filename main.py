from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left = Motor(Port.B)
right = Motor(Port.D,Direction.COUNTERCLOCKWISE)
robot = DriveBase(left, right, 56, 112)

def second(a):
    return a * 1000

robot.drive(300, 0)
wait(second(3))
robot.stop()

