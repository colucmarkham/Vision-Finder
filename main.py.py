from machine import Pin, time_pulse_us
import time

# Ultrasonic pins
TRIG = Pin(2, Pin.OUT)
ECHO = Pin(3, Pin.IN)

# Buzzer on GP15
BUZZER = Pin(15, Pin.OUT)

def get_distance():
    TRIG.low()
    time.sleep_us(2)

    TRIG.high()
    time.sleep_us(10)
    TRIG.low()

    duration = time_pulse_us(ECHO, 1, 30000)
    if duration <= 0:
        return None

    distance = (duration / 2) / 29.1
    return distance

while True:
    d = get_distance()

    print("Distance:", d, "cm")

    # VERY OBVIOUS BEEPING
    if d is not None and d < 80:     # start beeping earlier
        if d > 70:
            delay = 0.40              # very slow beeps
        elif d > 50:
            delay = 0.25              # slow beeps
        elif d > 30:
            delay = 0.15              # medium beeps
        elif d > 15:
            delay = 0.07              # fast beeps
        else:
            delay = 0.03              # extremely fast beeps

        BUZZER.on()
        time.sleep(delay)
        BUZZER.off()
        time.sleep(delay)

    else:
        BUZZER.off()

    time.sleep(0.05)