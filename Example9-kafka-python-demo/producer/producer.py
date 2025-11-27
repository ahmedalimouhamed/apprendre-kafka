from kafka import KafkaProducer
import time, json, random

producer = None

while producer is None:
    try:
        producer = KafkaProducer(
            bootstrap_servers="kafka:9092",
            value_serializer= lambda v: json.dumps(v).encode('utf-8')
        )
        print("producer connected to kafka")
    except Exception as e:
        print("kafka not ready, retrying...")
        time.sleep(3)

while True:
    message = {
        "id": random.randint(1, 1000),
        "text": "Hello kafka"
    }
    producer.send("demo-topic", value=message)
    print("message sent: ", message)
    time.sleep(1)