import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from datetime import datetime
from scipy.stats import linregress
import matplotlib.dates as mdates


plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 25
interval = 1
titlesize = 30
fsize = 30
legendsize = 17


# columns_to_keep = ['cpu', 'memory', 'disk_usage', 'iops', 'label', 'Label']
columns_to_keep = [
    "cpu",
    "memory",
    "disk_usage",
    "iops",
    "qps",
    "slow_queries",
    "aborted_clients",
    "label",
    "Label",
]

ws = "10min"


def set_cpu(ax, i, df):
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

    offset = 300
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_cpu"] = poly_func(df["days"]) + offset

    # 分类数据点
    df["color"] = np.where(df[mt] < df["fitted_cpu"], "blue", "red")

    # # 绘制大于拟合曲线的点（红色）
    # ax.scatter(
    #     df[df["color"] == "red"]["timestamp"],
    #     df[df["color"] == "red"][mt],
    #     color="red",
    #     label="Anomaly",
    #     alpha=0.7,
    #     s=5,
    #     zorder=5,
    # )

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 1500
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_iops(ax, i, df):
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

    offset = 100
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_iops"] = poly_func(df["days"]) + offset

    # 分类数据点：大于拟合曲线值的为红色，小于的为蓝色
    df["color"] = np.where(df[mt] > df["fitted_iops"], "red", "blue")

    # ax.scatter(
    #     df[df["color"] == "red"]["timestamp"],
    #     df[df["color"] == "red"][mt],
    #     color="red",
    #     label="Above Fitted Line",
    #     alpha=0.7,
    #     s=5,
    #     zorder=5,
    # )
    

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")
    
    # # 绘制拟合曲线
    # ax.plot(df["timestamp"], df["fitted_iops"], color='black', linestyle='--', label='Fitted Line')

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 450
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_slow_queries(ax, i, df):
    mt = "slow_queries"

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

    # 定义异常范围
    def is_anomaly(value):
        return value > 1

    # 分类数据点
    df["anomaly"] = df[mt].apply(is_anomaly)

    # 绘制异常点（红色）
    anomaly_points = df[df["anomaly"]]
    ax.scatter(
        anomaly_points["timestamp"],
        anomaly_points[mt],
        color="red",
        label="Anomaly",
        alpha=0.7,
        s=5,
        zorder=5,
    )

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加图例
    ax.legend(loc="upper right", fontsize=legendsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 15
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_qps(ax, i, df):
    mt = "qps"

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

    offset = 30
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_qps"] = poly_func(df["days"]) + offset

    # 分类数据点
    df["color"] = np.where(df[mt] < df["fitted_qps"], "blue", "red")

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

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 150
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_aborted_clients(ax, i, df):
    mt = "aborted_clients"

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

    offset = 0.1
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_ac"] = poly_func(df["days"]) + offset

    # 分类数据点
    df["color"] = np.where(df[mt] < df["fitted_ac"], "blue", "red")

    # # 绘制大于拟合曲线的点（红色）
    # ax.scatter(
    #     df[df["color"] == "red"]["timestamp"],
    #     df[df["color"] == "red"][mt],
    #     color="red",
    #     label="Anomaly",
    #     alpha=0.7,
    #     s=5,
    #     zorder=5,
    # )

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 3
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


def set_threads_created(ax, i, df):
    mt = "threads_created"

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

    offset = 1
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_tc"] = poly_func(df["days"]) + offset

    # 分类数据点
    df["color"] = np.where(df[mt] < df["fitted_tc"], "blue", "red")

    # # 绘制大于拟合曲线的点（红色）
    # ax.scatter(
    #     df[df["color"] == "red"]["timestamp"],
    #     df[df["color"] == "red"][mt],
    #     color="red",
    #     label="Anomaly",
    #     alpha=0.7,
    #     s=5,
    #     zorder=5,
    # )

    # 绘制时序曲线
    ax.plot(df["timestamp"], df[mt], linestyle="-")

    # 设置标题和标签
    ax.set_xlabel("Timestamp", fontsize=fsize)
    ax.set_ylabel(mt, fontsize=fsize)

    # 添加网格
    ax.grid(True)

    # 调整 x 轴刻度间距
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))  # 小时刻度间隔
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))  # 格式化显示小时

    # 调整 y 轴刻度
    n = 3
    ax.set_ylim(-0.05 * n, 1.1 * n)
    ax.set_yticks([0, n / 3, 2 * n / 3, n])

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")


if __name__ == "__main__":
    metrics = [
        "cpu",
        "iops",
        "slow_queries",
        "qps",
        "aborted_clients",
        "threads_created",
    ]

    # # 创建 1×3 的子图布局
    # fig, axes = plt.subplots(2, 3, figsize=(30, 10))  # 2 行 3 列

    # i = 0
    # # 读取逗号分隔的txt文件
    # df = pd.read_csv("data.txt", delimiter=",", header=0)  # m2s

    # set_cpu(axes[0][0], i, df)
    # set_iops(axes[0][1], i, df)
    # set_slow_queries(axes[0][2], i, df)

    # set_qps(axes[1][0], i, df)
    # set_aborted_clients(axes[1][1], i, df)
    # set_threads_created(axes[1][2], i, df)



    # 创建 2×2 的子图布局
    fig, axes = plt.subplots(2, 2, figsize=(20, 10))  # 2 行 2 列

    i = 0
    # 读取逗号分隔的txt文件
    df = pd.read_csv("/home/yyy/mysql/analyze/data.txt", delimiter=",", header=0)  # m2s

    set_cpu(axes[0][0], i, df)
    set_iops(axes[0][1], i, df)

    set_aborted_clients(axes[1][0], i, df)
    set_threads_created(axes[1][1], i, df)

    # 自动调整布局
    plt.tight_layout()

    # 保存图像
    plt.savefig("point&segment2.png")

    # 显示图表
    plt.show()
