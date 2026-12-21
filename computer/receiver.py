from storage import add_data
import json
import paho.mqtt.client as mqtt
from config import MQTT_USER, MQTT_PASSWORD

# MQTT Broker 設定
MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883

# MQTT Topic
MQTT_TOPIC = "D1546852/aita/esp32/co2"


# MQTT 連線成功後執行
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("MQTT 連線成功")

        # 訂閱感測資料，QoS 設為 1
        client.subscribe(MQTT_TOPIC, qos=1)

        print("已訂閱：", MQTT_TOPIC)
    else:
        print("MQTT 連線失敗：", reason_code)


# 收到 MQTT 訊息後執行
def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        print("收到感測器資料")
        print("CO2：", data["co2"])
        print("溫度：", data["temperature"])
        print("濕度：", data["humidity"])
        print("狀態：", data["status"])
        print("設備：", data["device"])

        # 儲存歷史紀錄
        add_data(data)

        print("歷史紀錄儲存成功")
        print("--------------------")

    except Exception as e:
        print("資料處理錯誤：", e)


# 啟動 MQTT 接收端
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


# 停止 MQTT 接收端
def stop_receiver(client):
    client.disconnect()
    client.loop_stop()