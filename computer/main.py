from storage import load_data
from analysis import average_co2, average_temperature, average_humidity
from analysis import max_co2, min_co2, count_status
from search import search_co2
from receiver import start_receiver, stop_receiver


# 顯示所有歷史紀錄
def show_history():
    data = load_data()

    if len(data) == 0:
        print("目前沒有歷史紀錄")
        return

    for item in data:
        print("--------------------")
        print("時間：", item["time"])
        print("CO2：", item["co2"], "ppm")
        print("溫度：", item["temperature"], "°C")
        print("濕度：", item["humidity"], "%")
        print("狀態：", item["status"])


# 顯示統計分析
def show_analysis():
    data = load_data()

    if len(data) == 0:
        print("目前沒有歷史紀錄")
        return

    print("\n===== 統計分析 =====")
    print(f"平均 CO2：{average_co2(data):.2f} ppm")
    print(f"最高 CO2：{max_co2(data)} ppm")
    print(f"最低 CO2：{min_co2(data)} ppm")
    print(f"平均溫度：{average_temperature(data):.2f} °C")
    print(f"平均濕度：{average_humidity(data):.2f} %")

    normal, attention, warning = count_status(data)

    print("正常次數：", normal)
    print("注意次數：", attention)
    print("警告次數：", warning)


# 搜尋 CO2 歷史紀錄
def search_history():
    data = load_data()

    if len(data) == 0:
        print("目前沒有歷史紀錄")
        return

    try:
        target = int(input("請輸入要搜尋的 CO2 數值："))
    except ValueError:
        print("輸入錯誤，請輸入整數")
        return

    result = search_co2(data, target)

    if len(result) == 0:
        print("找不到符合的紀錄")
        return

    print(f"找到 {len(result)} 筆紀錄")

    for item in result:
        print("--------------------")
        print("時間：", item["time"])
        print("CO2：", item["co2"], "ppm")
        print("溫度：", item["temperature"], "°C")
        print("濕度：", item["humidity"], "%")
        print("狀態：", item["status"])


# 主程式
def main():
    client = start_receiver()

    try:
        while True:
            print("\n===== 室內環境二氧化碳濃度監測與提醒系統 =====")
            print("1. 查看所有歷史紀錄")
            print("2. 查看統計分析")
            print("3. 依 CO2 數值搜尋歷史紀錄")
            print("4. 離開系統")

            choice = input("請輸入選項：").strip()

            if choice == "1":
                show_history()

            elif choice == "2":
                show_analysis()

            elif choice == "3":
                search_history()

            elif choice == "4":
                print("系統已結束")
                break

            else:
                print("輸入錯誤，請重新輸入")

    finally:
        stop_receiver(client)


if __name__ == "__main__":
    main()