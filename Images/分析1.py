import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. 讀取數據 (當初在寫這裡的時候,我不知道Sheet1不能與捷徑合併在一起只寫一行。又是一個不眠夜來找癥結點。)
file_path = r"C:\Users\weiju\OneDrive\桌面\weight_data.xlsx"
df = pdf = pd.read_excel(file_path, sheet_name="Sheet1")

# 強制轉成數字
df["Time(s)"] = pd.to_numeric(df["Time(s)"], errors="coerce")
df["Weight(g)"] = pd.to_numeric(df["Weight(g)"], errors="coerce")
df["水位變化量(ml)"] = pd.to_numeric(df["水位變化量(ml)"], errors="coerce")

# 移除空值
df = df.dropna()

# 移除無限值
df = df[np.isfinite(df["Time(s)"])]
df = df[np.isfinite(df["Weight(g)"])]
df = df[np.isfinite(df["水位變化量(ml)"])]
# 2. 提取變數
x = df['Time(s)']
y1 = df['Weight(g)']
y2 = df['水位變化量(ml)']

# 解決 Matplotlib 的中文顯示問題 (Windows 預設為微軟正黑體)
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'PingFang HK', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 建立總圖：包含上下兩張子圖
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12))

# 分析 1: 時間 vs 重量
# 繪製原始數據的折線圖
ax1.plot(x, y1, 'o-', color='skyblue', label='實際數據 (折線)', markersize=4)

# 線性擬合 (一次方程式: y = ax + b)
z1_1 = np.polyfit(x, y1, 1)
p1_1 = np.poly1d(z1_1)
ax1.plot(x, p1_1(x), 'r--', linewidth=2, label=f'線性擬合: y={z1_1[0]:.4f}x + {z1_1[1]:.4f}')

# 曲線擬合 (二次方程式: y = ax^2 + bx + c)
z1_2 = np.polyfit(x, y1, 2)
p1_2 = np.poly1d(z1_2)
ax1.plot(x, p1_2(x), 'g:', linewidth=2, label='二次曲線擬合')

ax1.set_title('時間 vs 重量 (Time vs Weight)', fontsize=14)
ax1.set_xlabel("Time (s)", fontsize=12)
ax1.xaxis.set_label_coords(0.97, -0.03)
ax1.set_ylabel("Weight (g)", fontsize=12, rotation=0)
ax1.yaxis.set_label_coords(-0.047, 0.95)
ax1.legend(fontsize=10)
ax1.grid(True, linestyle='--', alpha=0.6)

# 計算並印出相關係數(我不會寫皮爾森相關係數這段代碼,這段是請教GPT生成的。)
corr1 = np.corrcoef(x, y1)[0, 1]
print(f"【時間與重量】的皮爾森相關係數 (r): {corr1:.4f}")

# 分析 2: 時間 vs 水位變化量
# 繪製原始數據的折線圖
ax2.plot(x, y2, 'o-', color='lightgreen', label='實際數據 (折線)', markersize=4)

# 線性擬合
z2_1 = np.polyfit(x, y2, 1)
p2_1 = np.poly1d(z2_1)
ax2.plot(x, p2_1(x), 'r--', linewidth=2, label=f'線性擬合: y={z2_1[0]:.4f}x + {z2_1[1]:.4f}')

# 曲線擬合
z2_2 = np.polyfit(x, y2, 2)
p2_2 = np.poly1d(z2_2)
ax2.plot(x, p2_2(x), 'b:', linewidth=2, label='二次曲線擬合')

ax2.set_title('時間 vs 水位變化量 (Time vs Water Level Change)', fontsize=14)
ax2.set_xlabel('Time (s)', fontsize=12)
ax2.xaxis.set_label_coords(0.97, -0.03)
ax2.set_ylabel('水位變化量(ml)', fontsize=12, rotation=0)
ax2.yaxis.set_label_coords(-0.047, 1.04)
ax2.legend(fontsize=10)
ax2.grid(True, linestyle='--', alpha=0.6)

# 計算並印出相關係數(我不會寫皮爾森相關係數這段代碼,這段是請教GPT生成的。)
corr2 = np.corrcoef(x, y2)[0, 1]
print(f"【時間與水位變化量】的皮爾森相關係數 (r): {corr2:.4f}")


plt.tight_layout()
plt.subplots_adjust(hspace=0.2)
plt.show()
