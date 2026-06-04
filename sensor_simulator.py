import random
import time

while True:
    temperature = random.randint(20, 50)
    humidity = random.randint(30, 80)

    print("Temperature:", temperature, "Humidity:", humidity)

    time.sleep(2)
