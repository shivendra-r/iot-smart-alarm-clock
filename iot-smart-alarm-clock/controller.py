import paho.mqtt.client as mqtt
import time

BROKER = "localhost"
TOPIC = "iot/alarm"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, 1883, 60)

def set_alarm():
    print("[Controller] Setting alarm...")
    client.publish(TOPIC, "SET_ALARM")

def stop_alarm():
    print("[Controller] Stopping alarm...")
    client.publish(TOPIC, "STOP_ALARM")

if __name__ == "__main__":
    while True:
        print("\nChoose: 1) Set Alarm  2) Stop Alarm  3) Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            set_alarm()
        elif choice == "2":
            stop_alarm()
        elif choice == "3":
            break
        time.sleep(1)
