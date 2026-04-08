import RPi.GPIO as GPIO


GPIO.setmode(GPIO.BCM)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(26,GPIO.IN,pull_up_down=GPIO.PUD_UP)

while True:
    PIR = GPIO.input(26)
    if (PIR == 1):
        GPIO.output(22,GPIO.HIGH)
        print("LED ON")
        
    elif (PIR == 0):
        GPIO.output(22,GPIO.LOW)
        print("LED OFF")