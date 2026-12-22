# 115-1-finalproject

# 1.專題名稱與一句話說明
**專題名稱:**室內環境二氧化碳濃度監測與提醒系統
**一句話說明:**當室內 CO₂ 濃度達到 800 ppm 時，系統發出提醒；達到 1,000 ppm 時啟動警報，並持續記錄環境數據。


# 2.解決的情境（使用者故事）
**解決的情境:**長時間待在室內時，使用者不容易直接察覺 CO₂ 濃度，也可能錯過開窗通風的時機。
**使用者故事:**身為一位長時間待在室內的人，我希望在 CO₂ 濃度達到 800 ppm 時收到提醒，達到 1,000 ppm 時收到警報，以便及時開窗通風。

# 3. 硬體清單與接線表
[硬體清單與接線表](docs/hardware.png)

# 4. 系統架構圖與裝置爆炸圖

[系統架構圖](docs/architecture.jpeg)
[裝置爆炸圖](docs/exploded_view.png)

# 5. MQTT Topic 規劃表

[MQTT Topic規劃表](docs/topic.jpeg)

# 6. 安裝與執行步驟

## 6.1設定 ESP32

1. 依照接線表連接二氧化碳感測器、LED 與蜂鳴器。
2. 在 ESP32 安裝 MicroPython。
3. 將 `esp32/` 中的 `main.py`、`sensor.py`、`mqtt_client.py` 上傳至 ESP32。
4. 將 `wifi_config.example.py` 複製為 `wifi_config.py`，填入 Wi-Fi 與 MQTT 帳密，再上傳至 ESP32。
5. 重新啟動 ESP32，確認感測器讀值及 MQTT 發布訊息正常。

## 6.2執行電腦端 Python 程式

先安裝 [uv](https://docs.astral.sh/uv/getting-started/installation/)，再於專案根目錄開啟終端機。

若電腦端需要 MQTT 帳密，請依 `src/config.example.py` 建立本機的 `src/config.py` 並填入設定。

```powershell
cd python
uv sync
uv run main.py
```

啟動後可在選單中查看歷史紀錄、統計分析，或依 CO₂ 數值搜尋紀錄。

## 6.3 開啟 Node-RED Dashboard

1. 安裝並啟動 Node-RED。
2. 開啟 `127.0.0.1:1880`。
3. 匯入 `node-red/flow.json`。
4. 在 MQTT 節點填入 Broker 位址、連接埠及帳密。
5. 按下 **Deploy**，再開啟 Dashboard 頁面。


# 7. 已知問題與未來工作

**已知問題:**

1. 感測器讀取異常:系統偶爾會發生 SCD41 感測器讀取失敗的情況，可能與接線或 I2C 通訊有關，目前尚未確認確切原因，後續仍需進一步確認排查。
2. 歷史資料儲存限制： 目前歷史資料儲存在電腦端的 JSON 檔案中，當 Python 程式未執行時，便無法持續儲存感測數據。

**未來工作:**

1. 靜音功能，讓使用者可透過 Dashboard 關閉或開啟蜂鳴器。
2. 新增手機推播通知，讓使用者不在裝置旁也能收到警報。

# 8. 參考資料與 AI 使用聲明

**參考資料:**

《基礎程式設計》課堂講義（授課教師提供）

**AI 使用聲明:**

本專題使用 ChatGPT 協助潤飾報告文字、撰寫電腦端search.py、receiver.py 與 storage.py的程式、分析Dashboard 無法同步的原因與修改function節點程式、main.py檔發生KeyboardInterrupt時，將主程式的結束處理與資源清理分開，使用 try...except...finally 那邊。
使用 Gemini 協助生成系統架構圖、網路與通訊規劃圖、程式架構圖與測試案例表