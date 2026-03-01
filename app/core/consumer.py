from confluent_kafka import Consumer
import os
import json

KAFKA_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")

def consume_events(topic: str, group_id: str = "ticket_service"):
    consumer = Consumer(
        topic,
        bootstrap_servers=KAFKA_SERVERS,
        group_id=group_id,
        auto_offset_reset="earliest",
        value_deserializer=lambda v: json.loads(v.decode("utf-8"))
    )
    return consumer