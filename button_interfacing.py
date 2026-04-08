# double button led on & off
"""import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM) # set numbering mode
GPIO.setup(22,GPIO.OUT)
GPIO.setup(27,GPIO.OUT)
GPIO.setup(26,GPIO.IN,pull_up_down=GPIO.PUD_UP)
GPIO.setup(19,GPIO.IN,pull_up_down=GPIO.PUD_UP)


while True:
    button1 = GPIO.input(26)
    button2 = GPIO.input(19)
    if(button1 == 0):
        GPIO.output(22,GPIO.HIGH)
        GPIO.output(27,GPIO.HIGH)
        print("LED ON")
        time.sleep(0.2)
        
    elif(button2 == 0):
        GPIO.output(22,GPIO.LOW)
        GPIO.output(27,GPIO.LOW)
        print("LED OFF")
        time.sleep(0.2)"""



# single button on off task chat gpt code 
"""import RPi.GPIO as GPIO
import time


GPIO.setmode(GPIO.BCM)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(27,GPIO.OUT)
GPIO.setup(26,GPIO.IN,pull_up_down=GPIO.PUD_UP)
led_state = 0

while True:
    button = GPIO.input(26)
    
    if (last_button_status == 1 and button == 0):
        led_state = not led_state
        
        if(led_state == True):
           GPIO.output(22,GPIO.HIGH)
           GPIO.output(27,GPIO.HIGH)
           print("LED ON")
           time.sleep(0.2)
           
        else:
            GPIO.output(22,GPIO.LOW)
            GPIO.output(27,GPIO.LOW)
            print("LED OFF")
            time.sleep(0.2)
        
last_button_status = button
time.sleep(0.05)"""


# single button on off code given by sir 
import RPi.GPIO as GPIO
import time


GPIO.setmode(GPIO.BCM)
GPIO.setup(22,GPIO.OUT)
GPIO.setup(27,GPIO.OUT)
GPIO.setup(26,GPIO.IN,pull_up_down=GPIO.PUD_UP)
led_state = 0

while True:
    if GPIO.input(26) == 0:
        led_state = not led_state
        if led_state:
            GPIO.output(22,GPIO.HIGH)
            GPIO.output(27,GPIO.HIGH)
            print("LED ON")
        else:
            GPIO.output(22,GPIO.LOW)
            GPIO.output(27,GPIO.LOW)
            print("LED OFF")
        time.sleep(0.3)
        while GPIO.input(26) == 0:
            pass
        while GPIO.input(26) == 1:
            pass
        
        