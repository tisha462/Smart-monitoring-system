from kafka import KafkaConsumer
import json
from ai_service import analyze_sensor

consumer = KafkaConsumer(
    'sensor-data',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Consumer Started...")

for message in consumer:

    data = message.value

    result = analyze_sensor(data)

    print(f"Sensor Data : {data}")
    print(f"AI Status   : {result}")
    print("-"*40)