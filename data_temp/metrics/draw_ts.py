import numpy as np
import pandas as pd
from scipy.io import savemat
from scipy import io
import time
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 25
fsize = 30


def find_continuous_segments(arr, value=1):
    """
    找出数组中等于指定值的连续段的起始和结束索引。
    
    参数:
    arr: 输入的一维数组
    value: 要查找的值，默认为 1
    
    返回:
    segments: 列表，每个元素是 (start_idx, end_idx) 的元组
    """
    # 找出所有 value 的位置
    positions = np.where(arr == value)[0]
    
    if len(positions) == 0:
        return []
    
    segments = []
    start = positions[0]
    
    for i in range(1, len(positions)):
        # 如果当前位置与前一个位置不连续
        if positions[i] != positions[i-1] + 1:
            segments.append((start, positions[i-1]))
            start = positions[i]
    
    # 添加最后一段
    segments.append((start, positions[-1]))
    
    return segments

if __name__ == "__main__":

    csv = pd.read_csv("/home/yyy/mysql/data_temp/metrics/mysql-0_metrics.csv")
    data = csv.iloc[:, :4].values
    label = csv.iloc[:, -1].values


    start = 11400
    N = 500
    end = start + N

    X = data[start:end, :]
    Y = label[start:end]
    X = np.c_[X, np.arange(X.shape[0])]
    YY=np.c_[Y, np.arange(Y.shape[0])]

    condition = Y == 1  # 创建一个布尔数组，表示 Y 中哪些元素等于 1
    X_filtered = X[condition, :]  # Y == 1 对应的 X
    X_remaining = X[~condition, :]  # 剩下的 X

    Y_filtered = YY[condition, :]
    print(Y_filtered)

    plt.figure(figsize=(8, 6))

    print(len(YY))
    segments = find_continuous_segments(YY[:,0],1)
    print(segments)



    i = 0

    plt.plot(X[:, -1], X[:, i], lw=2, color="orange")

    i = 3

    plt.plot(X[:, -1], X[:, i], lw=2)

    # # 添加多段红色阴影（异常段）
    plt.axvspan(71, 138, color="red", alpha=0.2, label="异常段 1")
    plt.axvspan(371, 439, color="red", alpha=0.2, label="异常段 2")



    plt.xlabel("Timestamp", fontsize=fsize)
    plt.ylabel("Metrics", fontsize=fsize)

    plt.xlim(0, 500)
    plt.ylim(0, 800)

    # 添加网格
    plt.grid(True)

    # 设置刻度线的方向
    plt.tick_params(axis="both", direction="in")

    # 自动调整布局
    plt.tight_layout()

    # 保存图像
    plt.savefig(f"output2.png")
