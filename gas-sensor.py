# @file    MQ5 Gas Sensor.py
# @author  Waveshare Team


from machine import Pin, ADC
import utime


# the analogue input gives a value 0-65535 and we need to scale it to a
# voltage between 0-3.3 and a percentage 0-100%
ADC_TO_VOLTS = 3.3 / 65535
ADC_TO_PCT = 100 / 65535

# analogue input in pin 26 (A0)
AIN = ADC(0)

# digital input on pin 22
DIN = Pin(22, Pin.IN)

# loop forever, printing data from the gas sensor
while True:
    # read the analogue value
    analogue_value = AIN.read_u16()

    # convert the analogue value 0-65535 to volts 0-3.3 and percentage
    analogue_voltage = analogue_value * ADC_TO_VOLTS
    analogue_pct = analogue_value * ADC_TO_PCT

    print(f"Current gas analogue reading = {analogue_value},"
          f" {analogue_voltage}V, {analogue_pct}%")

    # use the digital input to determine if there's gas: 0 = gas; 1 = no gas
    if DIN.value() == 0:
    #if analogue_voltage > 1:
        print("Gas detected!")
    else:
        print("No gas detected.")

    # wait for 1 second before looping
    utime.sleep(1)
