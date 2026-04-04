import smbus
import RPi.GPIO as GPIO
import time
import VL53L0X as vl

sensor1_xshut = 16
sensor2_xshut = 20
AllSensor_xshut = [sensor1_xshut, sensor2_xshut]

GPIO.setwarning(False)
GPIO.setmode(GPIO.BCM)

GPIO.setup(sensor1_xshut, GPIO.OUT)
GPIO.setup(sensor2_xshut, GPIO.OUT)
GPIO.output(sensor1_xshut, GPIO.HIGH)
GPIO.output(sensor2_xshut, GPIO.HIGH)

sensor1 = vl.VL53L0X(16,
    0x39, vl.Pi_Compatible_Voltage, 0.25, 500
    )

sensor2 = vl.VL53L0X(20,
    0x38, vl.Pi_Compatible_Voltage, 0.25, 500
    )
SensorList = [sensor1, sensor2]


def main():
    vl.push_addr_updates(SensorList, AllSensor_xshut)


main()