import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from datetime import datetime
from scipy.stats import linregress
import matplotlib.dates as mdates


plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 25
interval = 8
titlesize = 30
fsize = 30
legendsize = 17

columns_to_keep = ['cpu', 'memory', 'disk_usage', 'iops', 'label', 'Label']
ws = "3h"

def set_all():
    for i in range(0,7):
        set_one(i)


def set_one(i):
    print(f'mysql-{i}_metrics')

    # 读取逗号分隔的txt文件
    df = pd.read_csv(f'/home/yyy/mysql/data_temp/metrics/mysql-{i}_metrics.txt', delimiter=',', header=0)

    aidx_cpu=set_cpu(i, df)
    aidx_iops=set_iops(i,df)

    # 求并集
    aidx_common = list(set(aidx_cpu) | set(aidx_iops))
    # print(aidx_common)

    # 初始化 Label 列，默认值为 0
    df['Label'] = 0.0
    # 将 aidx_common 中索引对应的 Label 设置为 1
    df.loc[aidx_common, 'Label'] = 1.0


    df = df[columns_to_keep]
    # 将数据保存为csv
    df.to_csv(f'/home/yyy/mysql/data_temp/metrics/mysql-{i}_metrics.csv', index=False, header=True)


def show_one(i,mt):
    print(f'mysql-{i}_metrics')
    print(mt)

    # 读取逗号分隔的txt文件
    df = pd.read_csv(f'/home/yyy/mysql/data_temp/metrics/mysql-{i}_metrics.txt', delimiter=',', header=0)


    # 将时间戳列转换为 datetime 类型
    df['timestamp'] = pd.to_datetime(df['timestamp'])


    columns_to_keep = ['timestamp', mt, 'label']
    df = df[columns_to_keep]



    # 打印 label 列中 NaN 的位置
    nan_indices = df['label'].index[df['label'].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")


    # 提取正常点（label=0）
    normal_points = df[df['label'] == 0]


    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # 绘制正常点（蓝色）
    plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # 绘制异常点（红色）
    anomaly_points = df[df['label'] == 1]
    plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3)


    # 设置标题和标签
    # plt.title(f'{mt} Over Time with Fitted Line', fontsize=14)
    plt.xlabel('Timestamp', fontsize=fsize)
    plt.ylabel(mt, fontsize=fsize)

    # 添加图例
    plt.legend(loc='upper right', fontsize=legendsize)

    ax = plt.gca()  # 获取当前坐标轴
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")

    # 添加网格
    plt.grid(True)

    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}.png')
    # plt.savefig('output.png')


def set_cpu(i, df):
    mt='cpu'
    print(mt)


    # 将时间戳列转换为 datetime 类型
    df['timestamp'] = pd.to_datetime(df['timestamp'])


    columns_to_keep = ['timestamp', mt, 'label']
    df = df[columns_to_keep]



    # 打印 label 列中 NaN 的位置
    nan_indices = df['label'].index[df['label'].isna()].tolist()
    if nan_indices:
        print(f"label 列在以下位置包含 NaN 值: {nan_indices}")
    else:
        print("label 列没有 NaN 值")


    # 提取正常点（label=0）
    normal_points = df[df['label'] == 0]

    # 定义窗口大小
    window_size = ws 

    # 按窗口分段计算最大值
    max_values = normal_points.resample(window_size, on='timestamp', closed='right', label='right')[mt].max().reset_index()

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

    offset = 0
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_cpu"] = poly_func(df["days"]) + offset


    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # # 绘制正常点（蓝色）
    # normal_points = df[df['label'] == 0]
    # plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # # 绘制异常点（红色）
    # anomaly_points = df[df['label'] == 1]
    # plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3)


    # 根据数据点与拟合曲线的关系设置不同颜色
    above_fitted = df[df[mt] > df["fitted_cpu"]]
    below_fitted = df[df[mt] <= df["fitted_cpu"]]
    
    plt.scatter(above_fitted['timestamp'], above_fitted[mt], color='red', label='Anomaly', alpha=0.7, s=3)
    plt.scatter(below_fitted['timestamp'], below_fitted[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # 绘制拟合线
    plt.plot(df["timestamp"], df["fitted_cpu"], color='black', linestyle='--', label='Fitted Line')


    # 设置标题和标签
    # plt.title(f'{mt} Over Time with Fitted Line', fontsize=14)
    plt.xlabel('Timestamp', fontsize=fsize)
    plt.ylabel(mt, fontsize=fsize)

    # 添加图例
    plt.legend(loc='upper right', fontsize=legendsize)

    ax = plt.gca()  # 获取当前坐标轴
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")

    # 添加网格
    plt.grid(True)


    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')


    # 获取大于拟合线的数据点索引
    above_fitted_indices = df.index[df[mt] > df['fitted_cpu']].tolist()
    # print(f"大于拟合线的数据点索引: {above_fitted_indices}")

    return above_fitted_indices


def set_iops(i, df):
    mt='iops'
    print(f'mysql-{i}_metrics')
    print(mt)

    # # 读取逗号分隔的txt文件
    # df = pd.read_csv(f'mysql-{i}_metrics.txt', delimiter=',', header=0)


    # 将时间戳列转换为 datetime 类型
    df['timestamp'] = pd.to_datetime(df['timestamp'])


    columns_to_keep = ['timestamp', mt, 'label']
    df = df[columns_to_keep]




    # 打印 label 列中 NaN 的位置
    nan_indices = df['label'].index[df['label'].isna()].tolist()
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

    offset = 0
    # 计算每个数据点在拟合曲线上的值
    df["days"] = (df["timestamp"] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df["fitted_iops"] = poly_func(df["days"]) + offset

    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # # 绘制正常点（蓝色）
    # normal_points = df[df["label"] == 0]
    # plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # # 绘制异常点（红色）
    # anomaly_points = df[df["label"] == 1]
    # plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3)


    # 根据数据点与拟合曲线的关系设置不同颜色
    above_fitted = df[df[mt] > df["fitted_iops"]]
    below_fitted = df[df[mt] <= df["fitted_iops"]]
    
    plt.scatter(above_fitted['timestamp'], above_fitted[mt], color='red', label='Anomaly', alpha=0.7, s=3)
    plt.scatter(below_fitted['timestamp'], below_fitted[mt], color='blue', label='Anomaly', alpha=0.7, s=3)

    # 绘制拟合线
    plt.plot(df["timestamp"], df["fitted_iops"], color='black', linestyle='--', label='Fitted Line')

    # 设置标题和标签
    # plt.title(f'{mt} Over Time with Fitted Line', fontsize=14)
    plt.xlabel('Timestamp', fontsize=fsize)
    plt.ylabel(mt, fontsize=fsize)

    # 添加图例
    plt.legend(loc='upper right', fontsize=legendsize)

    ax = plt.gca()  # 获取当前坐标轴
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=interval))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))

    # 设置刻度线的方向
    ax.tick_params(axis="both", direction="in")



    # 添加网格
    plt.grid(True)

    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')

    # 获取异常数据点的索引
    anomaly_indices = df.index[df[mt] > df['fitted_iops']].tolist()
    # print(f"异常数据点的索引: {anomaly_indices}")

    return anomaly_indices


if __name__ == '__main__':
    metrics=['cpu','iops']
    
    i=0
    show_one(i,'cpu')
    show_one(i,'iops')
    set_one(i)
    # set_all()