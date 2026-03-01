import os
import json

TESTING = os.getenv("TESTING", "0") == "1"

if not TESTING:
    from confluent_kafka import Producer
    producer = Producer({"bootstrap.servers": os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")})
else:
    producer = None  # mock

def send_event(topic: str, event: dict):
    if TESTING:
        return  # skip in tests
    producer.produce(topic, json.dumps(event).encode("utf-8"))
    producer.flush()