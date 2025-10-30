import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import matplotlib.dates as mdates

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 25
interval = 8
titlesize = 30
fsize = 30
legendsize = 17


ws = "3h"

def show_cpu(ax, df):
    mt = "cpu"

    # 将时间戳列转换为 datetime 类型
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    columns_to_keep = ["timestamp", mt, "label"]
    df = df[columns_to_keep]

    # 打印 label 列中 NaN 的位置
    nan_indices = df["label"].index[df["label"].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")

    # 提取正常点和异常点
    normal_points = df[df["label"] == 0]
    anomaly_points = df[df['label'] == 1]

    # 绘制正常点（蓝色）
    ax.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3, zorder=5)

    # 绘制异常点（红色）
    ax.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3, zorder=5)


    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 1250
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 5, 2 * n / 5, 3 * n / 5, 4 * n / 5, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")

def set_cpu(ax, df):
    mt = "cpu"

    # 将时间戳列转换为 datetime 类型
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    columns_to_keep = ["timestamp", mt, "label"]
    df = df[columns_to_keep]

    # 打印 label 列中 NaN 的位置
    nan_indices = df["label"].index[df["label"].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")

    # 提取正常点（label=0）
    normal_points = df[df["label"] == 0]

    # 定义窗口大小
    window_size = ws

    # 按窗口分段计算最大值
    max_values = (
        normal_points.resample(
            window_size, on="timestamp", closed="right", label="right"
        )[mt]
        .max()
        .reset_index()
    )

    # 将 timestamp 转换为数值（从起始时间的天数）
    max_values["days"] = (
        max_values["timestamp"] - max_values["timestamp"].min()
    ).dt.total_seconds() / (24 * 3600)

    # 拟合多项式曲线
    degree = 3  # 多项式次数
    coeffs = np.polyfit(max_values["days"], max_values[mt], degree)  # 拟合多项式系数
    poly_func = np.poly1d(coeffs)  # 创建多项式函数

    # 计算拟合曲线的范围（覆盖整个数据集的时间范围）
    min_timestamp = df["timestamp"].min()  # 数据集的最小时间戳

    offset = -2
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_cpu"] = poly_func(df["days"]) + offset

    # 分类数据点
    df["color"] = np.where(df[mt] < df["fitted_cpu"], "blue", "red")

    # 绘制大于拟合曲线的点（红色）
    ax.scatter(
        df[df["color"] == "red"]["timestamp"],
        df[df["color"] == "red"][mt],
        color="red",
        label="Anomaly",
        alpha=0.7,
        s=5,
        zorder=5,
    )
    ax.scatter(
        df[df["color"] == "blue"]["timestamp"],
        df[df["color"] == "blue"][mt],
        color="blue",
        label="Normal",
        alpha=0.7,
        s=5,
        zorder=5,
    )

    # # 绘制时序曲线
    # ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 绘制拟合曲线
    ax.plot(df["timestamp"], df["fitted_cpu"], color='black', linestyle='--', label='Fitted Line')

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 1250
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 5, 2 * n / 5, 3 * n / 5, 4 * n / 5, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")

def show_iops(ax, df):
    mt = "iops"

    # 将时间戳列转换为 datetime 类型
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    columns_to_keep = ["timestamp", mt, "label"]
    df = df[columns_to_keep]

    # 打印 label 列中 NaN 的位置
    nan_indices = df["label"].index[df["label"].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")

    # 提取正常点和异常点
    normal_points = df[df["label"] == 0]
    anomaly_points = df[df['label'] == 1]

    # 绘制正常点（蓝色）
    ax.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3, zorder=5)

    # 绘制异常点（红色）
    ax.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3, zorder=5)


    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 250
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 5, 2 * n / 5, 3 * n / 5, 4 * n / 5, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_iops(ax, df):
    mt = "iops"

    # 将时间戳列转换为 datetime 类型
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    columns_to_keep = ["timestamp", mt, "label"]
    df = df[columns_to_keep]

    # 打印 label 列中 NaN 的位置
    nan_indices = df["label"].index[df["label"].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")

    # 提取正常点（label=0）
    normal_points = df[df["label"] == 0]

    # 定义窗口大小
    window_size = ws

    # 按窗口分段计算最大值
    max_values = (
        normal_points.resample(
            window_size, on="timestamp", closed="right", label="right"
        )[mt]
        .max()
        .reset_index()
    )

    # 将 timestamp 转换为数值（从起始时间的天数）
    max_values["days"] = (
        max_values["timestamp"] - max_values["timestamp"].min()
    ).dt.total_seconds() / (24 * 3600)

    # 拟合多项式曲线
    degree = 3  # 多项式次数
    coeffs = np.polyfit(max_values["days"], max_values[mt], degree)  # 拟合多项式系数
    poly_func = np.poly1d(coeffs)  # 创建多项式函数

    # 计算拟合曲线的范围（覆盖整个数据集的时间范围）
    min_timestamp = df["timestamp"].min()  # 数据集的最小时间戳

    offset = -2
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_iops"] = poly_func(df["days"]) + offset

    # 分类数据点：大于拟合曲线值的为红色，小于的为蓝色
    df["color"] = np.where(df[mt] > df["fitted_iops"], "red", "blue")

    ax.scatter(
        df[df["color"] == "red"]["timestamp"],
        df[df["color"] == "red"][mt],
        color="red",
        label="Above Fitted Line",
        alpha=0.7,
        s=5,
        zorder=5,
    )
    ax.scatter(
        df[df["color"] == "blue"]["timestamp"],
        df[df["color"] == "blue"][mt],
        color="blue",
        label="Normal",
        alpha=0.7,
        s=5,
        zorder=5,
    )

    # # 绘制时序曲线
    # ax.plot(df["timestamp"], df[mt], linestyle="-")
    
    # 绘制拟合曲线
    ax.plot(df["timestamp"], df["fitted_iops"], color='black', linestyle='--', label='Fitted Line')

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 250
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 5, 2 * n / 5, 3 * n / 5, 4 * n / 5, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


if __name__ == '__main__':
    # 创建 2×2 的子图布局
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))  # 2 行 2 列

    # 读取逗号分隔的txt文件
    df = pd.read_csv("/home/yyy/mysql/data_temp/metrics/mysql-0_metrics.txt", delimiter=",", header=0)  # m2s
    # 打印 CSV 文件的所有列名来检查
    print(df.columns.tolist())

    show_cpu(axes[0][0], df)
    show_iops(axes[0][1], df)

    set_cpu(axes[1][0], df)
    set_iops(axes[1][1], df)



    # 自动调整布局
    plt.tight_layout()

    # 保存图像
    plt.savefig("2_2.png")

    # 显示图表
    plt.show()