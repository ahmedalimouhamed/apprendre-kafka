from kafka import KafkaConsumer
import json, time

print("Consumer starting, waiting for Kafka...")

consumer = None
while consumer is None:
    try:
        consumer = KafkaConsumer(
            "fastapi-topic",
            bootstrap_servers=["localhost:9092"],
            value_deserializer=lambda v: json.loads(v.decode("utf-8")),
            auto_offset_reset="earliest",
            enable_auto_commit=True
        )
        print("Consumer connected to Kafka, ready to receive messages!")
    except Exception as e:
        print("Kafka not ready, retrying in 5 seconds...")
        time.sleep(5)

print("Consumer loop starting...")

for msg in consumer:
    print("New message received:", msg.value)
