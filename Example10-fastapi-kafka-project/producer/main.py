from fastapi import FastAPI
from kafka import KafkaProducer
import json, time

app = FastAPI()

time.sleep(20)

producer = None

while producer is None:
    try:
        producer = KafkaProducer(
            bootstrap_servers=["localhost:9092"],
            value_serializer=lambda x: json.dumps(x).encode("utf-8"),
        )
        print("producer connected to kafka")
    except Exception as e:
        print("kafka not ready, retrying...")
        time.sleep(3)


@app.get('/')
def home():
    return {"message": "FastApi kafka producer OK"}

@app.post("/send")
def send_message(msg: str):
    data = {"message": msg, "timestamp": time.time()}
    producer.send("fastapi-topic", data)
    producer.flush()
    return {"status": "sent", "data": data}