import paho.mqtt.client as mqtt
import time

BROKER = "localhost"
TOPIC = "iot/alarm"

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    if message == "SET_ALARM":
        print("[ALARM] Alarm set! Waiting to trigger...")
        time.sleep(3)  # simulate delay
        print("[ALARM] ⏰ Ring Ring! Wake up!")
    elif message == "STOP_ALARM":
        print("[ALARM] Alarm stopped.")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)
client.on_message = on_message

print("Alarm Clock running... Waiting for alarm commands.")
client.loop_forever()
