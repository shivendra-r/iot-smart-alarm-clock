from flask import Flask, render_template, request, redirect, url_for
import paho.mqtt.client as mqtt

app = Flask(__name__)

# MQTT Configuration
MQTT_BROKER = "localhost"   # or "127.0.0.1"
MQTT_PORT = 1883
MQTT_TOPIC_SET = "alarm/set"
MQTT_TOPIC_STOP = "alarm/stop"

# Global alarm status
alarm_status = "No alarm set"

# Initialize MQTT client
client = mqtt.Client()
client.connect(MQTT_BROKER, MQTT_PORT, 60)

@app.route("/", methods=["GET", "POST"])
def index():
    global alarm_status
    if request.method == "POST":
        if "set_alarm" in request.form:
            alarm_time = request.form["alarm_time"]
            client.publish(MQTT_TOPIC_SET, alarm_time)
            alarm_status = f"Alarm set for {alarm_time}"
        elif "stop_alarm" in request.form:
            client.publish(MQTT_TOPIC_STOP, "stop")
            alarm_status = "Alarm stopped"
        return redirect(url_for("index"))
    return render_template("index.html", alarm_status=alarm_status)

if __name__ == "__main__":
    app.run(debug=True)
