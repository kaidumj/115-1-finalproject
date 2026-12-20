# 計算平均 CO2
def average_co2(data):
    total = 0

    for item in data:
        total += item["co2"]

    return total / len(data)


# 計算平均溫度
def average_temperature(data):
    total = 0

    for item in data:
        total += item["temperature"]

    return total / len(data)


# 計算平均濕度
def average_humidity(data):
    total = 0

    for item in data:
        total += item["humidity"]

    return total / len(data)


# 找出最高 CO2
def max_co2(data):
    highest = data[0]["co2"]

    for item in data:
        if item["co2"] > highest:
            highest = item["co2"]

    return highest


# 找出最低 CO2
def min_co2(data):
    lowest = data[0]["co2"]

    for item in data:
        if item["co2"] < lowest:
            lowest = item["co2"]

    return lowest


# 統計各狀態次數
def count_status(data):
    normal = 0
    attention = 0
    warning = 0

    for item in data:
        if item["status"] == "正常":
            normal += 1
        elif item["status"] == "注意":
            attention += 1
        elif item["status"] == "警告":
            warning += 1

    return normal, attention, warning