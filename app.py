print("Hello from GitHub! Pico 2W pulled me.")
import time, machine
led = machine.Pin("LED", machine.Pin.OUT)
for _ in range(3):
    led.toggle(); time.sleep(0.25)
    led.toggle(); time.sleep(0.25)
