import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setup(26,GPIO.IN,pull_up_down=GPIO.PUD_UP)
GPIO.setup(27,GPIO.IN,pull_up_down=GPIO.PUD_UP)
GPIO.setup(23,GPIO.OUT)
GPIO.setup(25,GPIO.OUT)

while True:
    button1 = GPIO.input(26)
    button2 = GPIO.input(27)
    if(button1 == 0):
        GPIO.output(23,GPIO.HIGH)
        GPIO.output(25,GPIO.LOW)
        print("Clockwise")
        while GPIO.input(26) == 0:
            pass
        while GPIO.input(27) == 1:
            pass
    elif(button2 == 0):
        GPIO.output(23,GPIO.LOW)
        GPIO.output(25,GPIO.HIGH)
        print("Anti Clockwise")
        while GPIO.input(27) == 0:
            pass
        while GPIO.input(  26) == 1:
            pass
    else:
        GPIO.output(23,GPIO.LOW)
        GPIO.output(25,GPIO.LOW)
    time.sleep(0.2)
        
    """time.sleep(3)
    GPIO.output(23,GPIO.LOW)
    GPIO.output(25,GPIO.LOW)
    print("Stop")
    time.sleep(3)"""