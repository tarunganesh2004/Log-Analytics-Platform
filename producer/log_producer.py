import random
import time
from datetime import datetime
from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers="localhost:9092")

ips = ["192.168.1.1", "192.168.1.2", "10.0.0.1", "172.16.0.5"]

urls = ["/home", "/login", "/products", "/cart", "/checkout", "/admin"]

methods = ["GET", "POST"]

statuses = [200, 200, 200, 404, 401, 500]

while True:

    log = (
        f"{random.choice(ips)}|"
        f"{datetime.now()}|"
        f"{random.choice(methods)}|"
        f"{random.choice(urls)}|"
        f"{random.choice(statuses)}"
    )

    producer.send("server_logs", value=log.encode())

    producer.flush()

    print(log)

    time.sleep(1)