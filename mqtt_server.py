import paho.mqtt.client as mqtt
import ssl

# HiveMQ Cloud details
BROKER = "41603c48fb1a4fe1b9a81944b93668a3.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "hivemq.webclient.1758280123118"
PASSWORD = "62#?ymgTZo18I,BNwAa:"
TOPIC = "#"


# Callback when connected
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(TOPIC)
    else:
        print("❌ Failed to connect, return code:", rc)


# Callback when a message is received
def on_message(client, userdata, msg):
    print(f"📩 {msg.topic}: {msg.payload.decode()}")


# Setup client
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)

# Enable TLS/SSL
client.tls_set(tls_version=ssl.PROTOCOL_TLS)

# Assign callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect and loop
client.connect(BROKER, PORT, keepalive=60)
client.loop_forever()