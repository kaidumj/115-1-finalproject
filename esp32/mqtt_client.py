import ujson
from umqtt.simple import MQTTClient
from wifi_config import *


def connect_mqtt():
    client = MQTTClient(
        CLIENT_ID,
        MQTT_BROKER,
        port=MQTT_PORT,
        user=MQTT_USER,
        password=MQTT_PASS,
        keepalive=60
    )

    client.connect()
    print("MQTT connected")

    return client


def send_data(client, co2, temp, hum):
    if co2 >= 1000:
        status = "警告"
    elif co2 >= 800:
        status = "注意"
    else:
        status = "正常"

    data = {
        "co2": co2,
        "temperature": temp,
        "humidity": hum,
        "status": status,
        "device": "online"
    }

    payload = ujson.dumps(data)

    client.publish(
        TOPIC_DATA,
        payload.encode(),
        qos=0,
        retain=True
    )

    print("MQTT 資料已發布:", payload)