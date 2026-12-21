from storage import add_data
import json
import paho.mqtt.client as mqtt
from config import MQTT_USER, MQTT_PASSWORD

MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883

MQTT_TOPIC = "D1546852/aita/esp32/co2"
TOPIC_CMD = "D1546852/aita/esp32/cmd"


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("MQTT 連線成功")
        client.subscribe(MQTT_TOPIC)
        print("已訂閱：", MQTT_TOPIC)
    else:
        print("MQTT 連線失敗：", reason_code)


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        print("收到感測器資料")
        print("CO2：", data["co2"])
        print("溫度：", data["temperature"])
        print("濕度：", data["humidity"])
        print("狀態：", data["status"])
        print("設備：", data["device"])

        add_data(data)
        print("歷史紀錄儲存成功")
        print("--------------------")

    except Exception as e:
        print("資料處理錯誤：", e)


def start_receiver():
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id="D1546852_pc"
    )

    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_start()

    return client


def send_buzzer_command(client, command):
    if command not in ("mute", "unmute"):
        print("指令錯誤")
        return

    if not client.is_connected():
        print("MQTT 尚未連線，無法傳送指令")
        return

    result = client.publish(
        TOPIC_CMD,
        command,
        qos=0,
        retain=False
    )

    if result.rc != mqtt.MQTT_ERR_SUCCESS:
        print("指令傳送失敗")
    elif command == "mute":
        print("已送出靜音指令")
    else:
        print("已送出恢復提醒指令")


def stop_receiver(client):
    client.disconnect()
    client.loop_stop()