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
    if r > 2000 and r < 4500:
        print("Detected colour is RED",r)
    if g > 1300 and g < 2070:
        print("Detected colour is GREEN",g)
    if b > 700 and b < 1243:
        print("Detected colour is BLUE",b)
    else:
        print("No colour detected")
    print("_______________")
    time.sleep(1)