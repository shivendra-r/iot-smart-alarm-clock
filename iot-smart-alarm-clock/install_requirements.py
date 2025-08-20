import subprocess
import sys

def install(package):
    """Install a package using pip"""
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def main():
    try:
        import flask
    except ImportError:
        print("Installing Flask...")
        install("flask")

    try:
        import paho.mqtt.client
    except ImportError:
        print("Installing Paho-MQTT...")
        install("paho-mqtt")

    print("✅ All required packages are installed!")

if __name__ == "__main__":
    main()
