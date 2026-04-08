import RPi.GPIO as GPIO
import time

ENA = 18
GPIO.setmode(GPIO.BCM)
GPIO.setup(23,GPIO.OUT)
GPIO.setup(25,GPIO.OUT)
GPIO.setup(ENA,GPIO.OUT)
pwm = GPIO.PWM(ENA,1000)
pwm.start(0)


while True:
    try:
        print("Increase Speed")
        for speed in range(0,101,10):
            pwm.ChangeDutyCycle(speed)
            GPIO.output(23,GPIO.HIGH)
            GPIO.output(25,GPIO.LOW)
            print("Speed=",speed,"%")
            time.sleep(3)
    except RuntimeError as error:
        print(f"Reading error: {error}")
        time.sleep(2)
    
        