import smbus
import RPi.GPIO as GPIO
import time
import VL53L0X_smbus_pololu_v2 as vl

sensor1_xshut = 16


GPIO.setwarning(False)
GPIO.setmode(GPIO.BCM)

GPIO.setup(sensor1_xshut, GPIO.OUT)
GPIO.output(sensor1_xshut, GPIO.HIGH)


sensor1 = vl.VL53L0X(16,
    0x39, vl.Pi_Compatible_Voltage, 0.25, 500
    )

sensor1.start_continuous_ranging_mode(500)
time.sleep(0.5)

while True:
    dist = sensor1.read_range_continuous_mm()
    print(dist)
    time.sleep(0.6)


