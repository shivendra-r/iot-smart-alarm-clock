import paho.mqtt.client as mqtt
import random
import time

BROKER = "localhost"
TOPIC = "iot/weather"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)

WEATHER = ["Sunny", "Rainy", "Cloudy", "Stormy"]

while True:
    condition = random.choice(WEATHER)
    print(f"[Weather] Current condition: {condition}")
    client.publish(TOPIC, condition)
    time.sleep(5)
