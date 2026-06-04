from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    data = {
        "sensor_id": random.randint(1, 5),
        "temperature": random.randint(20, 50),
        "humidity": random.randint(30, 80)
    }

    producer.send("sensor-data", data)
    print("Sent:", data)

    time.sleep(2)