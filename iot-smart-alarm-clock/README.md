# IoT Smart Alarm Clock (Simulation)

This project simulates an IoT-based Smart Alarm Clock using **MQTT protocol** without any hardware.  
It consists of:
- **alarm_clock.py** → Core alarm system
- **controller.py** → User sets/stops alarms
- **weather_simulator.py** → Simulates weather conditions
- **dashboard.py** → GUI with buttons for controlling alarm
- **requirements.txt** → Dependencies
- **screenshots/** → Contains project screenshots

## How It Works
1. Run Mosquitto MQTT broker.
2. Start `alarm_clock.py` to simulate the alarm system.
3. Start `controller.py` or `dashboard.py` to control alarm.
4. (Optional) Run `weather_simulator.py` to broadcast weather data.
5. Alarm rings after a short delay when set.

## Run Commands
```bash
# Start MQTT Broker
"C:\Program Files\mosquitto\mosquitto.exe" -v

# Run Alarm Clock
python alarm_clock.py

# Run Controller
python controller.py

# Run Dashboard
python dashboard.py

# Run Weather Simulator (optional)
python weather_simulator.py
