# Imports go at the top
from microbit import *
import radio

i2cAddr = 0x2a

# For wheels
leftwheel  = 0
rightwheel = 1
backward = 0
forward  = 1
i2cBuf = bytearray([0x00, 0x00])


# Set the wheel speed function
# wheel: 0 = left wheel, 1 = right wheel
# direction: 0 = backward, 1 = forward
# speed: 0--100
def setWheelSpeed(wheel, direction, speed):
    # Important! The speed is between 0 and 100.
    if speed > 100:      
        speed = 100
    elif speed < 0:
        speed = 0
       
    if wheel == leftwheel:
        i2cBuf[0] = 0x05  # left wheel register 
        if direction == forward:
            # speed value, 101 is the default required data.
            i2cBuf[1] = 101     
        elif direction == backward:
            i2cBuf[1] = speed
        i2c.write(i2cAddr, i2cBuf)
       
    if wheel == rightwheel:         
        i2cBuf[0] = 0x06  # right wheel register
        if direction == forward:
            i2cBuf[1] = speed     
        elif direction == backward:
            # speed value, 101 is the default required data.
            i2cBuf[1] = speed + 101
        i2c.write(i2cAddr, i2cBuf)
    
# Display image
display.show(Image.HAPPY)
sleep(400)

# Configure the radio
radio.config(group=1)
radio.on()

# Car stop
setWheelSpeed(leftwheel, backward, 0)
setWheelSpeed(rightwheel, forward, 0)

# Wait for the button_B of Micro:bit to be pressed 
# before executing the code
while True:
    if button_b.is_pressed():
        break

# Code in a 'while True:' loop repeats forever
while True:
    xData = 0
    yData = 0
    
    xy = ''
    xyData = 0
    message = radio.receive()
    if message != None:
        # Gets the first character of a string.
        xy = message[0]  
        # Gets the second to last character of a string.
        xyData = message[1:]   
        # Converts a string to a number.
        xyData = int(xyData)   

        if xy == 'x':
            xData = xyData
        if xy == 'y':
            yData = xyData
    
    
    if xData + yData >= 0:
        setWheelSpeed(leftwheel, forward, xData + yData)
    if xData + yData < 0:
        setWheelSpeed(leftwheel, backward, abs(xData + yData))   
    if yData - xData >= 0:
        setWheelSpeed(rightwheel, forward, yData - xData)
    if yData + xData < 0:
        setWheelSpeed(rightwheel, backward, abs(yData - xData))    
     

