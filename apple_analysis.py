import pandas as pd
import matplotlib.pyplot as plt

# 中文图表兼容
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取Excel，第一行作为表头
df = pd.read_excel(r"C:\Users\333\Desktop\apple_finance.xlsx", header=0)
# A列设为行索引（财务指标）
df = df.set_index(df.columns[0])

# 自动提取所有年份列，不用手动写日期字符串
years = df.columns.tolist()
print("表格所有年份：", years)

# 提取四大指标数据
revenue = df.loc["收入"].values
net_profit = df.loc["归母净利润"].values
gross_rate = df.loc["销售毛利率"].values
roe = df.loc["净资产收益率"].values

# 图1：营收、净利润
plt.figure(figsize=(10, 5))
plt.plot(years, revenue, marker="o", linewidth=2, label="年度营收(亿美元)")
plt.plot(years, net_profit, marker="s", linewidth=2, label="归母净利润(亿美元)")
plt.title("苹果2021-2025年营收与净利润走势")
plt.xticks(rotation=30)
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# 图2：毛利率、ROE对比
plt.figure(figsize=(10, 5))
plt.plot(years, gross_rate, marker="o", label="销售毛利率")
plt.plot(years, roe / 10, marker="s", label="净资产收益率(÷10缩放)")
plt.title("苹果历年毛利率与净资产收益率变化")
plt.xticks(rotation=30)
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# 输出数据
print("\n五年营收数据：", revenue)
print("五年归母净利润：", net_profit)
print("五年销售毛利率：", gross_rate)