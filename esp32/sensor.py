import time
from machine import Pin, I2C, PWM

SDA_PIN = 33
SCL_PIN = 32
SCD41_ADDR = 0x62

i2c = I2C(
    0,
    sda=Pin(SDA_PIN),
    scl=Pin(SCL_PIN),
    freq=100000
)

led = Pin(23, Pin.OUT)
buzzer = PWM(Pin(25))
buzzer.freq(2000)
buzzer.duty(0)


def crc8(data):
    crc = 0xFF

    for b in data:
        crc ^= b

        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ 0x31) & 0xFF
            else:
                crc = (crc << 1) & 0xFF

    return crc


def send_command(cmd):
    i2c.writeto(
        SCD41_ADDR,
        cmd.to_bytes(2, "big")
    )


def start_sensor():
    print("開始初始化 SCD41")
    print("I2C 掃描結果:", i2c.scan())

    send_command(0x3F86)
    time.sleep_ms(500)

    send_command(0x21B1)
    time.sleep(5)

    print("SCD41 啟動完成")


def read_sensor():
    send_command(0xE4B8)
    time.sleep_ms(2)

    ready = i2c.readfrom(SCD41_ADDR, 3)

    if crc8(ready[0:2]) != ready[2]:
        raise ValueError("CRC error")

    if (((ready[0] << 8) | ready[1]) & 0x07FF) == 0:
        return None

    send_command(0xEC05)
    time.sleep_ms(2)

    data = i2c.readfrom(SCD41_ADDR, 9)

    for i in range(0, 9, 3):
        if crc8(data[i:i+2]) != data[i+2]:
            raise ValueError("CRC error")

    co2 = (data[0] << 8) | data[1]
    temp_raw = (data[3] << 8) | data[4]
    hum_raw = (data[6] << 8) | data[7]

    temp = -45 + 175 * temp_raw / 65536
    hum = 100 * hum_raw / 65536

    return co2, round(temp, 2), round(hum, 2)


def buzzer_off():
    buzzer.duty(0)


def control_alarm(co2):
    led.value(0)
    buzzer_off()

    if co2 >= 1000:
        led.value(1)
        buzzer.duty(512)
        return "警告"

    elif co2 >= 800:
        led.value(1)
        buzzer.duty(512)
        time.sleep(0.2)
        buzzer_off()
        return "注意"

    else:
        return "正常"


def stop_sensor():
    led.value(0)
    buzzer_off()

    try:
        send_command(0x3F86)
        time.sleep_ms(500)
    except Exception:
        pass