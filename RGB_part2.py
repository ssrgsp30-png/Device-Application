import time
import board
import busio
import adafruit_tcs34725

i2c = busio.I2C(board.SCL, board.SDA)
sensor = adafruit_tcs34725.TCS34725(i2c)

sensor.integration_time = 100
sensor.gain = 4
print("TCS34725 color sensor running...")

while True:
    r,g,b,c = sensor.color_raw
    if r > g and r > b:
        print("Detected color is Red",r)
    elif g > r and g > b:
        print("Detected color is Green",g)
    elif b > r and b > g:
        print("Detected color is Blue",b)
    else:
        print("No color detect")
    time.sleep(1)