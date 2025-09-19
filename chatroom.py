import paho.mqtt.client as mqtt
import ssl
import threading

#===CONFIGURATION===
BROKER = "f48aae9cc5ed4a89b083372d351cc40f.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "hivemq.webclient.1758280123118"
PASSWORD = "62#?ymgTZo18I,BNwAa:"
CHAT_TOPIC = "Chat/room" #shared chat room topic

#  ASK USER FOR NAME
name = input(" enter your name:")

#=== CALLBACKS===

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to HiveMQ Cloud!")
        client.subscribe(CHAT_TOPIC)
    else:
        print("❌ Failed to connect, return code:", rc)

def on_message(client, userdata, msg):
    message = msg.payload.decode()
    if not message.startswith(f"{name}:"): #DONT SHOW YOUR OWN MESSAGE
        print(f"\n {message}")
        print(" your message:",end='',flush=True)


        client = mqtt.Client()
        client.username_pw_set(USERNAME, PASSWORD)
        client.tls_set(tls_version=ssl.PROTOCOL_TLS)
        client.on_connect = on_connect
        client.on_message = on_message
        client.connect(BROKER, PORT, keepalive=60)


        threading.thread(target=client.loop_forever, daemon=True).start()

        
    
