import serial
import pandas as pd
import time

# ===== Arduino COM埠 =====
arduino = serial.Serial('COM13', 9600)

# 等待Arduino重啟
time.sleep(2)

# ===== 儲存資料 =====
data_list = []

print("開始記錄資料...")

try:

    while True:

        # 讀取Arduino資料
        line = arduino.readline().decode().strip()

        print(line)

        # 分割資料
        split_data = line.split(",")

        # 避免標題行
        if split_data[0] == "TIME":
            continue

        # 正常資料
        if len(split_data) == 2:

            arduino_time = (split_data[0])

            weight = float(split_data[1])

            # 加入list
            data_list.append({
                "Time(s)": arduino_time,
                "Weight(g)": weight
            })

except KeyboardInterrupt:

    print("停止記錄")

# ===== 存Excel =====

df = pd.DataFrame(data_list)

df.to_excel(
    r"C:\Users\weiju\OneDrive\桌面\weight_data(2).xlsx",
    index=False
)