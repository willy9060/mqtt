import time
import paho.mqtt.client as mqtt

broker = "localhost"  # or IP of Raspberry Pi if running remotely
port = 1883 # this is the default port the broker runs on

client = mqtt.Client()
client.connect(broker, port, 60)

topics = {
    "globalcode/decimal": ["22.5", "23.0", "23.5"],
    "globalcode/percentage": ["60%", "62%", "65%"],
    "globalcode/string": ["System online", "All clear", "Warning!"],
}

for i in range(3):  # send 3 rounds of messages
    for topic, messages in topics.items():
        message = messages[i]
        client.publish(topic, message)
        print(f"Published '{message}' to topic '{topic}'")
    time.sleep(2)

client.disconnect()