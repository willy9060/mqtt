import paho.mqtt.client as mqtt

TOPIC = "globalcode/#"
BROKER = "localhost"
PORT = 1883

# Callback when connected
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to Broker!")
        client.subscribe(TOPIC)
    else:
        print("❌ Failed to connect, return code:", rc)

# Callback when a message is received
def on_message(client, userdata, msg):
    print(f"📩 {msg.topic}: {msg.payload.decode()}")

# Setup client
client = mqtt.Client()

# Assign callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect and loop
client.connect(BROKER, PORT, keepalive=60)
client.loop_forever()


