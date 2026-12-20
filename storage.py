import json
import os
from datetime import datetime

FILE_PATH = "data/history.json"


# 讀取歷史紀錄
def load_data():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


# 儲存歷史紀錄
def save_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


# 新增一筆紀錄
def add_data(data):
    history = load_data()

    data["time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    history.append(data)

    save_data(history)