import subprocess
import os

def run_command_1(command):
    try:
        # 使用 subprocess.run 执行命令，并捕获输出
        result = subprocess.run(command, capture_output=False, text=True, check=True)
        print("Locust 命令执行成功")
        return result.stdout
    except subprocess.CalledProcessError as e:
        # 如果命令执行失败，捕获异常并返回错误信息
        print(f"Locust 命令执行失败: {e}")
        return f"Command failed with error: {e.stderr}"
    
def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=False, text=True, check=True)
        print("Locust 命令执行成功")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Locust 命令执行失败: {e}")
        return f"Command failed with error: {e.stderr}"



# 定义要执行的 locust 命令
normal_all_commond="locust -f normal_all.py --headless -u 50 -r 5 -t 60s"
normal_select_commond="locust -f normal_select.py --headless -u 100 -r 10 -t 10s"
abnormal_insert_commond="locust -f abnormal_insert.py --headless -u 100 -r 10 -t 10s"
abnormal_select_1_commond="locust -f abnormal_select_1.py --headless -u 100 -r 100 -t 10s"
abnormal_select_2_commond="locust -f abnormal_select_2.py --headless -u 100 -r 100 -t 10s"
abnormal_select_pod_commond="locust -f abnormal_select_pod_6.py --headless -u 100 -r 100 -t 10s"
abnormal_api0_commond="locust -f abnormal_api0.py --headless -u 1000 -r 1000 -t 10s"
abnormal_deadlock0_commond="locust -f abnormal_deadlock0.py --headless -u 100 -r 10 -t 10s"
abnormal_frequency_commond="locust -f abnormal_frequency.py --headless -u 10000 -r 1000 -t 10s"

locust_command_0="locust -f test.py --headless -u 100 -r 10 -t 10s"

first_insert_commond="locust -f others/first_insert.py --headless -u 10 -r 10 -t 10s"
abnormal_api_commond="locust -f abnormal_api.py --headless -u 1000 -r 100 -t 30s"
abnormal_deadlock_commond="locust -f abnormal_deadlock.py --headless -u 100 -r 5 -t 120s"

normal_insert_commond="locust -f normal/normal_insert.py --headless -u 30 -r 5 -t 60s"  
normal_delete_commond="locust -f normal/normal_delete.py --headless -u 30 -r 5 -t 60s"
normal_select_commond="locust -f normal/normal_select.py --headless -u 100 -r 100 -t 60s"
normal_update_commond="locust -f normal/normal_update.py --headless -u 30 -r 5 -t 60s"
normal_select_complex_commond="locust -f normal/normal_select_complex.py --headless -u 50 -r 10 -t 60s"


def init():
    mysql_0_connect="kubectl port-forward pod/mysql-0 3306:3306 &"
    run_command(mysql_0_connect)

    mysql_1_connect="kubectl port-forward pod/mysql-1 3307:3306 &"
    run_command(mysql_1_connect)

    mysql_2_connect="kubectl port-forward pod/mysql-2 3308:3306 &"
    run_command(mysql_2_connect)

    mysql_3_connect="kubectl port-forward pod/mysql-3 3309:3306 &"
    run_command(mysql_3_connect)

    mysql_4_connect="kubectl port-forward pod/mysql-4 3305:3306 &"
    run_command(mysql_4_connect)

    mysql_5_connect="kubectl port-forward pod/mysql-5 3304:3306 &"
    run_command(mysql_5_connect)

    mysql_6_connect="kubectl port-forward pod/mysql-6 3303:3306 &"
    run_command(mysql_6_connect)


if __name__ == "__main__":
    # init()
    if not os.path.exists("/home/yyy/mysql/data/logs"):
        os.makedirs("/home/yyy/mysql/data/logs")


    with open("/home/yyy/mysql/data/logs/logs.txt",'w') as file:
        pass

    with open("/home/yyy/mysql/data/logs/sqls.txt",'w') as file2:
        file2.write("timestamp,ip:port,detail_type,sql_command,label,exe_time,status\n")

    run_command(abnormal_api_commond)


