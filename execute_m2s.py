from apscheduler.schedulers.background import BackgroundScheduler
from multiprocessing import Process
import datetime
import subprocess
import random
import time
import os
from datetime import timedelta



# 执行命令
def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=False, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Command failed with error: {e.stderr}"



# 正常
normal_all_commond="locust -f locust/normal_all.py --headless -u 50 -r 5 -t 60s"
# normal_select_commond="locust -f locust/normal_select.py --headless -u 50 -r 5 -t 60s"
pkill_locust="pkill -9 locust"

def normal_all():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="normal_all"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[normal][{begin_time}][{function_name}]\n")
        run_command(normal_all_commond)

# def normal_select():
#     with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
#         function_name="normal_select"
#         print(f"{function_name} executed at {datetime.datetime.now()}")
#         begin_time=datetime.datetime.now()
#         file.write(f"[normal][{begin_time}][{function_name}]\n")
#         run_command(normal_select_commond)



# 数据库异常
abnormal_insert_commond="locust -f locust/abnormal_insert.py --headless -u 50 -r 5 -t 120s"
abnormal_select_1_commond="locust -f locust/abnormal_select_1.py --headless -u 100 -r 100 -t 120s"
abnormal_select_2_commond="locust -f locust/abnormal_select_2.py --headless -u 100 -r 100 -t 120s"
abnormal_api_commond="locust -f locust/abnormal_api.py --headless -u 100 -r 100 -t 30s"
abnormal_deadlock_commond="locust -f locust/abnormal_deadlock.py --headless -u 50 -r 5 -t 120s"
abnormal_frequency_commond="locust -f locust/abnormal_frequency.py --headless -u 10000 -r 100 -t 60s"

abnormal_select_pod_0_commond="locust -f locust/abnormal_select_pod_0.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_1_commond="locust -f locust/abnormal_select_pod_1.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_2_commond="locust -f locust/abnormal_select_pod_2.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_3_commond="locust -f locust/abnormal_select_pod_3.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_4_commond="locust -f locust/abnormal_select_pod_4.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_5_commond="locust -f locust/abnormal_select_pod_5.py --headless -u 100 -r 100 -t 120s"
abnormal_select_pod_6_commond="locust -f locust/abnormal_select_pod_6.py --headless -u 100 -r 100 -t 120s"

def abnormal_insert():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_insert"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_insert_commond)

def abnormal_select_1():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_1"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_1_commond)

def abnormal_select_2():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_2"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_2_commond)

def abnormal_api():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_api"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_api_commond)
def abnormal_apis():
    process = Process(target=abnormal_api)
    process.start()
    time.sleep(60)  
    run_command(pkill_locust)
    process.terminate()
    process.join()

def abnormal_deadlock():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_deadlock"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_deadlock_commond)

def abnormal_frequency():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_frequency"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_frequency_commond)

def abnormal_select_pod_0():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_0"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_0_commond)

def abnormal_select_pod_1():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_1"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_1_commond)


def abnormal_select_pod_2():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_2"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_2_commond)


def abnormal_select_pod_3():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_3"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_3_commond)


def abnormal_select_pod_4():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_4"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_4_commond)


def abnormal_select_pod_5():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_5"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_5_commond)

def abnormal_select_pod_6():
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name="abnormal_select_pod_6"
        print(f"{function_name} executed at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        file.write(f"[database_abnormal][{begin_time}][{function_name}]\n")
        run_command(abnormal_select_pod_6_commond)




database_abnormal = [
    abnormal_insert,
    abnormal_select_1,
    abnormal_select_2,
    abnormal_apis,
    abnormal_deadlock,
    abnormal_frequency
    ]

# database_abnormal_selects = [
#     abnormal_select_pod_0,
#     abnormal_select_pod_1,
#     abnormal_select_pod_2,
#     abnormal_select_pod_3,
#     abnormal_select_pod_4,
#     abnormal_select_pod_5,
#     abnormal_select_pod_6
#     ]

database_abnormal_selects = {
    0: abnormal_select_pod_0,
    1: abnormal_select_pod_1,
    2: abnormal_select_pod_2,
    3: abnormal_select_pod_3,
    4: abnormal_select_pod_4,
    5: abnormal_select_pod_5,
    6: abnormal_select_pod_6
}


select_pod_number = 0

# 系统异常
def network_delay_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/network-delay.yaml"
def network_delay_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/network-delay.yaml"

def memory_stress_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/memory-stress.yaml"
def memory_stress_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/memory-stress.yaml"

def cpu_stress_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/cpu-stress.yaml"
def cpu_stress_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/cpu-stress.yaml"

def io_stress_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/io-stress.yaml"
def io_stress_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/io-stress.yaml"

def network_partition_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/network-partition.yaml"
def network_partition_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/network-partition.yaml"

def pod_failure_start():
    global select_pod_number
    return f"kubectl apply -f chaos/chaos_{select_pod_number}/pod-failure.yaml"
def pod_failure_stop():
    global select_pod_number
    return f"kubectl delete -f chaos/chaos_{select_pod_number}/pod-failure.yaml"

delete1='kubectl patch networkchaos network-delay -p \'{"metadata":{"finalizers":null}}\' --type=merge'
delete2='kubectl patch stresschaos memory-stress -p \'{"metadata":{"finalizers":null}}\' --type=merge'
delete3='kubectl patch stresschaos cpu-stress -p \'{"metadata":{"finalizers":null}}\' --type=merge'
delete4='kubectl patch iochaos io-stress -p \'{"metadata":{"finalizers":null}}\' --type=merge'
delete5='kubectl patch networkchaos network-partition -p \'{"metadata":{"finalizers":[]}}\' --type=merge'
delete6='kubectl patch podchaos pod-failure -p \'{"metadata":{"finalizers":[]}}\' --type=merge'

def network_delay():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"network_delay_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(network_delay_start())
        time.sleep(360)  # 暂停6分钟
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete1)
        run_command(network_delay_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")

def memory_stress():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"memory_stress_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(memory_stress_start())
        time.sleep(360)  
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete2)
        run_command(memory_stress_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")

def cpu_stress():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"cpu_stress_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(cpu_stress_start())
        time.sleep(360)  
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete3)
        run_command(cpu_stress_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")

def io_stress():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"io_stress_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(io_stress_start())
        time.sleep(360)  
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete4)
        run_command(io_stress_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")

def network_partition():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"network_partition_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(network_partition_start())
        time.sleep(360)  
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete5)
        run_command(network_partition_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")

def pod_failure():
    global select_pod_number
    with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
        function_name=f"pod_failure_{select_pod_number}"
        print(f"{function_name} start at {datetime.datetime.now()}")
        begin_time=datetime.datetime.now()
        run_command(pod_failure_start())
        time.sleep(360)  
        print(f"{function_name} stop at {datetime.datetime.now()}")
        run_command(delete6)
        run_command(pod_failure_stop())
        end_time=datetime.datetime.now()
        file.write(f"[system_abnormal][{begin_time}][{end_time}][{function_name}]\n")


system_abnormal = [
    network_delay,
    memory_stress,
    cpu_stress,
    io_stress,
    network_partition,
    pod_failure
    ]



# 使用集合来记录已执行过的函数，集合可以保证元素唯一性
executed_database_abnormal = set()
executed_system_abnormal = set()  
executed_database_abnormal_selects = set()

def random_pod_number():
    global select_pod_number
    select_pod_number = random.randint(0, 6)
    # 获取对应的函数
    database_abnormal_selects_function = database_abnormal_selects.get(select_pod_number)
    database_abnormal_selects_function()

# def random_database_abnormal():
#     # 随机选择两个不同的函数
#     database_abnormal_functions = random.sample(database_abnormal, 2)
#     return database_abnormal_functions[0], database_abnormal_functions[1]
 
# def random_system_abnormal():
#     system_abnormal_functions = random.sample(system_abnormal, 2)
#     return system_abnormal_functions[0], system_abnormal_functions[1]

 

 # 数据库异常
def execute_database_abnormal_1():
    executed_database_abnormal.clear()
    chosen_function = random.choice(database_abnormal)
    executed_database_abnormal.add(chosen_function)
    chosen_function()

def execute_database_abnormal_2():
    chosen_function = random.choice(database_abnormal)
    while chosen_function in executed_database_abnormal:
        chosen_function = random.choice(database_abnormal)

    executed_database_abnormal.add(chosen_function)
    chosen_function()

# 系统异常
def execute_system_abnormal_1():
    global select_pod_number
    executed_system_abnormal.clear()
    chosen_function = random.choice(system_abnormal)
    executed_system_abnormal.add(chosen_function)
    chosen_function()

def execute_system_abnormal_2():
    global select_pod_number
    chosen_function = random.choice(system_abnormal)
    while chosen_function in executed_system_abnormal:
        chosen_function = random.choice(system_abnormal)

    executed_system_abnormal.add(chosen_function)
    chosen_function()

#pods查询异常
def execute_database_abnormal_selects_1():
    executed_database_abnormal_selects.clear()
    chosen_function = random.choice(database_abnormal_selects)
    executed_database_abnormal_selects.add(chosen_function)
    chosen_function()

def execute_database_abnormal_selects_2():
    chosen_function = random.choice(database_abnormal_selects)
    while chosen_function in executed_database_abnormal_selects:
        chosen_function = random.choice(database_abnormal_selects)

    executed_database_abnormal_selects.add(chosen_function)
    chosen_function()





# 清空所有执行列表、停止所有系统异常
def init():
    executed_database_abnormal.clear()
    executed_database_abnormal_selects.clear()
    executed_system_abnormal.clear()

    global select_pod_number
    for i in range(0, 7):
        select_pod_number = i
        run_command(network_delay_stop())
        run_command(memory_stress_stop())
        run_command(cpu_stress_stop())
        run_command(io_stress_stop())
        run_command(network_partition_stop())
        run_command(pod_failure_stop())

    run_command(pkill_locust)

    if not os.path.exists("/home/yyy/mysql/data/logs"):
        os.makedirs("/home/yyy/mysql/data/logs")

    with open("/home/yyy/mysql/data/logs/logs.txt",'w') as file:
        pass

    with open("/home/yyy/mysql/data/logs/sqls.txt",'w') as file2:
        file2.write("timestamp\tip:port\tdetail_type\tsql_command\tlabel\texe_time\tstatus\n")


    


# 创建后台调度器
scheduler = BackgroundScheduler()


# 添加任务，设置定时器
def add_jobs():
    # 移除之前添加过的所有任务，避免重复添加（如果有需要重新配置任务的情况）
    scheduler.remove_all_jobs()
    # 添加任务，在每天10-12点，14-17点，19-21点执行异常函数
    for hour in range(10, 12):
        scheduler.add_job(execute_database_abnormal_1, 'cron', hour=hour, minute='*/5')
        scheduler.add_job(execute_database_abnormal_2, 'cron', hour=hour, minute='*/5')
    for hour in range(14, 17):
        for minute in range(0, 60, 10):  # 每10分钟
            trigger_time = datetime.datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # 添加 random_pod_number 任务，提前 1 秒触发
            scheduler.add_job(
                random_pod_number, 
                'date', 
                run_date=trigger_time - timedelta(seconds=2), 
                id=f'random_pod_number_{hour}_{minute}'
            )
            
            # 添加其他任务，按正常时间触发
            scheduler.add_job(
                execute_system_abnormal_1, 
                'date', 
                run_date=trigger_time, 
                id=f'execute_system_abnormal_1_{hour}_{minute}'
            )
            scheduler.add_job(
                execute_system_abnormal_2, 
                'date', 
                run_date=trigger_time, 
                id=f'execute_system_abnormal_2_{hour}_{minute}'
            )
    for hour in range(19, 21):
        scheduler.add_job(execute_database_abnormal_1, 'cron', hour=hour, minute='*/5')
        scheduler.add_job(execute_database_abnormal_2, 'cron', hour=hour, minute='*/5')

    # 添加任务，在其他时间执行正常函数
    normal_hours = list(range(0, 10)) + list(range(12, 14)) + list(range(17, 19)) + list(range(21, 24))
    for hour in normal_hours:
        scheduler.add_job(normal_all, 'cron', hour=hour, minute='*/10')

def execute():

    add_jobs()

    # 获取当前时间和结束时间
    start_time = datetime.datetime.now()
    end_time = start_time + datetime.timedelta(days=7)

    scheduler.start()
    try:
        # 保持主程序运行，让调度器可以在后台持续工作
        while datetime.datetime.now() < end_time:
            pass
    except (KeyboardInterrupt, SystemExit):
        # 当接收到中断信号（如Ctrl+C）时，关闭调度器
        scheduler.shutdown()



if __name__ == "__main__":
    
    init()

    execute()





