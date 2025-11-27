from kafka import KafkaConsumer
import json, time

consumer = None

while consumer is None:
    try:
        consumer = KafkaConsumer(
            "demo-topic",
            bootstrap_servers="kafka:9092",
            value_deserializer=lambda v: json.loads(v.decode('utf-8')),
            auto_offset_reset="earliest",
            enable_auto_commit=True,
            group_id="my-group"
        )
        print("consumer connected to kafka")
    except Exception as e:
        print("kafka not ready, retrying...")
        time.sleep(3)

for message in consumer:
    print("message received: ", message.value)
    