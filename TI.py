from machine import Pin, PWM
from time import sleep

servo = PWM(Pin(26), freq=50)

while True:
    print("Servo draait")
    servo.duty_ns(1500000)
    sleep(2)

    print("Servo draait terug")
    servo.duty_ns(1700000)
    sleep(2)