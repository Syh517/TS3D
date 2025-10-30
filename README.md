# TS3D

## 异常注入

运行 *multiprocess.py* 文件，启动两个进程p1进程负责注入异常，p2进程负责采集各个节点的指标数据。
```bash
python multiprocess.py
```
负责注入异常的代码有以下五个，分别是：*execute_m2m.py*, *execute_m2s.py*, *execute_s2m.py*, *execute_s2s.py*, *execute_all.py*。他们分别代表不同的异常注入场景，分别代表在同一时间下将多种异常注入多个节点；将多种异常注入单个节点；将单种异常注入多个节点；将单种异常注入单个节点；以及更加复杂的全异常注入场景。

负责进行各个节点的指标数据的采集的代码为 *process_data/get_data.py*。


## 相关重要文件

### chaos 

chaos 文件夹中包含了系统级异常的注入代码，其中 chaos 文件夹下的各个 yaml 文件中存放了 chaos 注入场景的配置文件。而各个 chaos_x 文件夹中存放了 chaos 注入指定单个节点x的代码, chaos_single 文件夹中存放了 chaos 注入随机单个节点的代码。

### locust 

locust 文件夹中是包含了数据库异常的注入代码，相关异常注入可以在 *locust/commands.py* 文件中进行测试。

### set_Lables

*data_temp/metrics/set_Lables.py* 实现了对指标数据集的label的调整


