import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from datetime import datetime
from scipy.stats import linregress


columns_to_keep = ['cpu', 'memory', 'disk_usage', 'iops', 'label', 'Label']


def set_all():
    for i in range(0,7):
        set_one(i)

 
def set_one(i):
    print(f'mysql-{i}_metrics')

    # 读取逗号分隔的txt文件
    df = pd.read_csv(f'mysql-{i}_metrics.txt', delimiter=',', header=0)

    aidx_cpu=set_cpu(i, df)
    aidx_memory=set_memory(i, df)
    aidx_diskusage=set_diskusage(i, df)
    aidx_iops=set_iops(0,df)

    # 求并集
    aidx_common = list(set(aidx_cpu) | set(aidx_iops))
    # aidx_common = list(set(aidx_cpu) | set(aidx_memory) | set(aidx_diskusage) | set(aidx_iops))
    # print(aidx_common)

    # 初始化 Label 列，默认值为 0
    df['Label'] = 0.0
    # 将 aidx_common 中索引对应的 Label 设置为 1
    df.loc[aidx_common, 'Label'] = 1.0


    df = df[columns_to_keep]
    # 将数据保存为csv
    df.to_csv(f'mysql-{i}_metrics.csv', index=False, header=True)


def show_one(i,mt):
    print(f'mysql-{i}_metrics')
    print(mt)

    # 读取逗号分隔的txt文件
    df = pd.read_csv(f'mysql-{i}_metrics.txt', delimiter=',', header=0)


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
    plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal (Label=0)', alpha=0.7, s=3)

    # 绘制异常点（红色）
    anomaly_points = df[df['label'] == 1]
    plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly (Label=1)', alpha=0.7, s=3)


    # 设置标题和标签
    plt.title(f'{mt} Over Time with Fitted Line (Max Values)', fontsize=14)
    plt.xlabel('Timestamp', fontsize=12)
    plt.ylabel(mt, fontsize=12)

    # 添加图例
    plt.legend(loc='upper left')

    # 添加网格
    plt.grid(True)

    # 自动调整布局
    plt.tight_layout()

    # plt.savefig(f'{mt}.png')
    plt.savefig('output.png')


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
    window_size = '5h'  

    # 按窗口分段计算最大值
    max_values = normal_points.resample(window_size, on='timestamp', closed='right', label='right')[mt].max().reset_index()

    # 将 timestamp 转换为数值（从起始时间的天数）
    max_values['days'] = (max_values['timestamp'] - max_values['timestamp'].min()).dt.total_seconds() / (24 * 3600)

    # 拟合斜线
    slope, intercept, _, _, _ = linregress(max_values['days'], max_values[mt])


    # 计算拟合线的范围（覆盖整个数据集的时间范围）
    min_timestamp = df['timestamp'].min()  # 数据集的最小时间戳
    max_timestamp = df['timestamp'].max()  # 数据集的最大时间戳

    # 将时间范围转换为天数
    # min_days = (min_timestamp - min_timestamp).days - 0.5  # 起始点（0）
    # max_days = (max_timestamp - min_timestamp).days + 1  # 结束点
    min_days = (min_timestamp - min_timestamp).days   # 起始点（0）
    max_days = (max_timestamp - min_timestamp).days  # 结束点

    # 生成拟合线的 x 值（天数）
    days_range = np.linspace(min_days, max_days, 100)  # 生成 100 个点，确保拟合线连续

    # 计算拟合线的 y 值（CPU）
    cpu_range = slope * days_range + intercept + 20

    # 将 days 转换回时间戳
    timestamp_range = min_timestamp + pd.to_timedelta(days_range, unit='D')

# 计算每个数据点在拟合线上的值
    df['days'] = (df['timestamp'] - min_timestamp).dt.total_seconds() / (24 * 3600)
    df['fitted_cpu'] = slope * df['days'] + intercept

    # 分类数据点
    df['color'] = np.where(df[mt] < df['fitted_cpu'], 'blue', 'red')

    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # 绘制小于拟合线的点（蓝色）
    plt.scatter(df[df['color'] == 'blue']['timestamp'], df[df['color'] == 'blue'][mt], color='blue', label='Below Fitted Line', alpha=0.7, s=3)

    # 绘制大于拟合线的点（红色）
    plt.scatter(df[df['color'] == 'red']['timestamp'], df[df['color'] == 'red'][mt], color='red', label='Above Fitted Line', alpha=0.7, s=3)

    # 绘制拟合线
    plt.plot(timestamp_range, cpu_range, color='black', linestyle='--', label='Fitted Line')

    # 设置标题和标签
    plt.title(f'{mt} Over Time with Fitted Line', fontsize=14)
    plt.xlabel('Timestamp', fontsize=12)
    plt.ylabel(mt, fontsize=12)

    # 添加图例
    plt.legend(loc='upper left')

    # 添加网格
    plt.grid(True)


    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')


    # 获取大于拟合线的数据点索引
    above_fitted_indices = df.index[df[mt] > df['fitted_cpu']].tolist()
    # print(f"大于拟合线的数据点索引: {above_fitted_indices}")

    return above_fitted_indices

def set_memory(i, df):
    mt='memory'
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


    # 计算 memory 列的变化率（差分）
    df['change_rate'] = df[mt].diff().abs()

    # 定义急剧变化的阈值（根据数据分布调整）
    threshold = 5  # 例如，变化率超过 5 视为急剧变化

    # 标记急剧变化的数据点
    df['abrupt_change'] = df['change_rate'] > threshold

    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # 绘制正常点（蓝色）
    normal_points = df[~df['abrupt_change']]
    plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # 绘制急剧变化点（红色）
    abrupt_change_points = df[df['abrupt_change']]
    plt.scatter(abrupt_change_points['timestamp'], abrupt_change_points[mt], color='red', label='Abrupt Change', alpha=0.7, s=3)

    # 设置标题和标签
    plt.title(f'{mt} Over Time with Abrupt Changes', fontsize=14)
    plt.xlabel('Timestamp', fontsize=12)
    plt.ylabel(mt, fontsize=12)

    # 添加图例
    plt.legend(loc='upper left')

    # 添加网格
    plt.grid(True)


    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')

    # 获取急剧变化的数据点索引
    abrupt_change_indices = df.index[df['abrupt_change']].tolist()
    # print(f"急剧变化的数据点索引: {abrupt_change_indices}")

    return abrupt_change_indices

def set_diskusage(i, df):
    mt='disk_usage'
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
    
    # 定义异常范围
    def is_anomaly(value):
        return value < 0.5

    # 分类数据点
    df['anomaly'] = df[mt].apply(is_anomaly)

    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # 绘制正常点（蓝色）
    normal_points = df[~df['anomaly']]
    plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # 绘制异常点（红色）
    anomaly_points = df[df['anomaly']]
    plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3)

    # 设置标题和标签
    plt.title(f'{mt} Over Time with Anomalies', fontsize=14)
    plt.xlabel('Timestamp', fontsize=12)
    plt.ylabel(mt, fontsize=12)

    # 添加图例
    plt.legend(loc='upper left')

    # 添加网格
    plt.grid(True)

    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')

    # 获取异常数据点的索引
    anomaly_indices = df.index[df['anomaly']].tolist()
    # print(f"异常数据点的索引: {anomaly_indices}")

    return anomaly_indices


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
    
    
        # 定义异常范围
    def is_anomaly(value):
        return value > 80

    # 分类数据点
    df['anomaly'] = df[mt].apply(is_anomaly)

    # 绘制散点图
    plt.figure(figsize=(10, 6))

    # 绘制正常点（蓝色）
    normal_points = df[~df['anomaly']]
    plt.scatter(normal_points['timestamp'], normal_points[mt], color='blue', label='Normal', alpha=0.7, s=3)

    # 绘制异常点（红色）
    anomaly_points = df[df['anomaly']]
    plt.scatter(anomaly_points['timestamp'], anomaly_points[mt], color='red', label='Anomaly', alpha=0.7, s=3)

    # 设置标题和标签
    plt.title(f'{mt} Over Time with Anomalies', fontsize=14)
    plt.xlabel('Timestamp', fontsize=12)
    plt.ylabel(mt, fontsize=12)

    # 添加图例
    plt.legend(loc='upper left')

    # 添加网格
    plt.grid(True)

    # 自动调整布局
    plt.tight_layout()

    plt.savefig(f'{mt}_update.png')

    # 获取异常数据点的索引
    anomaly_indices = df.index[df['anomaly']].tolist()
    # print(f"异常数据点的索引: {anomaly_indices}")

    return anomaly_indices


if __name__ == '__main__':
    metrics=['cpu','memory','disk_usage','iops','qps','slow_queries','aborted_clients']
    
    i=0
    # show_one(i,'iops')
    # set_one(i)
    set_all()