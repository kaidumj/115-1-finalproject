import time
import network
from wifi_config import *
import mqtt_client
import sensor


def wifi_connect():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if not wlan.isconnected():
        wlan.connect(WIFI_SSID, WIFI_PASSWORD)

        for _ in range(20):
            if wlan.isconnected():
                break
            time.sleep(1)

    if not wlan.isconnected():
        raise RuntimeError("Wi-Fi connect failed")

    print("WiFi connected")
    print("IP:", wlan.ifconfig()[0])

    return wlan


def main():
    client = None
    sensor_started = False

    try:
        wlan = wifi_connect()
        client = mqtt_client.connect_mqtt()

        sensor.start_sensor()
        sensor_started = True

        while True:
            try:
                result = sensor.read_sensor()

                if result is None:
                    time.sleep(1)
                    continue

                co2, temp, hum = result
                status = sensor.control_alarm(co2)

                print("CO2:", co2)
                print("溫度:", temp)
                print("濕度:", hum)
                print("狀態:", status)

            except (OSError, ValueError) as e:
                print("感測器讀取錯誤:", e)
                time.sleep(5)
                continue

            try:
                mqtt_client.send_data(client, co2, temp, hum)

            except Exception as e:
                print("MQTT 錯誤:", repr(e))

                try:
                    client.disconnect()
                except Exception:
                    pass

                client = None

                while client is None:
                    time.sleep(5)

                    try:
                        if not wlan.isconnected():
                            wlan = wifi_connect()

                        client = mqtt_client.connect_mqtt()

                    except Exception as e:
                        print("MQTT 重連失敗:", e)

            time.sleep(5)

    except KeyboardInterrupt:
        print("程式停止")

    finally:
        try:
            if sensor_started:
                sensor.stop_sensor()
        except KeyboardInterrupt:
            print("感測器停止程序被中斷")
        finally:
            if client is not None:
                try:
                    client.disconnect()
                    print("MQTT disconnected")
                except Exception:
                    pass


if __name__ == "__main__":
    main()