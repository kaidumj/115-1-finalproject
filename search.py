# 使用遞迴搜尋 CO2
def search_co2(data, target, index=0):
    """遞迴搜尋符合 CO2 數值的歷史紀錄"""

    # 終止條件
    if index >= len(data):
        return []

    # 建立結果串列
    result = []

    # 判斷是否符合搜尋數值
    if data[index]["co2"] == target:
        result.append(data[index])

    # 遞迴搜尋下一筆
    return result + search_co2(data, target, index + 1)