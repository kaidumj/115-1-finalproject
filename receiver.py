from storage import add_data
import json
import paho.mqtt.client as mqtt
from config import MQTT_USER, MQTT_PASSWORD

# MQTT 設定
MQTT_BROKER = "mqtt.clearsky.idv.tw"
MQTT_PORT = 1883


MQTT_TOPIC = "D1546852/aita/esp32/co2"


# 連線成功時執行
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("MQTT 連線成功")
        client.subscribe(MQTT_TOPIC)
        print("已訂閱：", MQTT_TOPIC)
    else:
        print("MQTT 連線失敗：", reason_code)


# 收到訊息時執行
# 收到訊息時執行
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
# 建立 MQTT Client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="D1546852_pc"
)

client.username_pw_set(MQTT_USER, MQTT_PASSWORD)

client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER, MQTT_PORT, 60)

client.loop_forever()