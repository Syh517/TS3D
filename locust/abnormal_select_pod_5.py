import os
import logging
import pymysql
from locust import HttpUser, between, task
from pymysql.cursors import DictCursor
from pymysql.err import MySQLError
import random
import string
from datetime import datetime
import re
import time

limit=3
return_null="return null"


# 设置日志记录
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MyUser(HttpUser):
    wait_time = between(1, 2)
    host = "http://example.com"  # 指定基础主机

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def on_start(self):
        # 初始化数据库连接
        self.node="10.244.0.26:3306"
        self.db_conn = self.create_db_connection()

    def on_stop(self):
        # 在用户生命周期结束时关闭数据库连接
        if hasattr(self, 'db_conn') and self.db_conn is not None:
            self.db_conn.close()

    def get_config(self, key, default):
        return os.getenv(key, default)

    def create_db_connection(self):
        with open("/home/yyy/mysql/data/logs/logs.txt",'a') as file:
            try:
                conn = pymysql.connect(
                    host=self.get_config("DB_HOST", "172.18.0.2"),
                    port=int(self.get_config("DB_PORT", 30889)),
                    user=self.get_config("DB_USER", "root"),
                    password=self.get_config("DB_PASSWORD", ""),
                    database="taxi",
                    charset="utf8mb4",
                    cursorclass=DictCursor
                )
                now = datetime.now()
                log="Database connection successful"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log="Database connection failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task
    def select_1(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_1"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT COUNT(*) AS total_drivers FROM drivers;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_2"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT COUNT(*) AS total_users FROM users;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_3(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_3"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT COUNT(*) AS total_orders FROM orders;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_4(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_4"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT COUNT(*) AS total_payments FROM payments;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_5(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_5"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT user_id, COUNT(*) AS order_count
                            FROM orders
                            GROUP BY user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_6(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_6"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT driver_id, COUNT(*) AS order_count
                            FROM orders
                            GROUP BY driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_7(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_7"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.user_id, COUNT(p.payment_id) AS payment_count
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_8(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_8"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.driver_id, COUNT(p.payment_id) AS payment_count
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_9(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_9"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT SUM(fare) AS total_amount FROM payments;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_10(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_10"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.user_id, SUM(p.fare) AS total_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_11(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_11"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.driver_id, SUM(p.fare) AS total_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_12(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_12"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT AVG(fare) AS average_amount FROM payments;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_13(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_13"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.user_id, AVG(p.fare) AS average_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_14(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_14"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.driver_id, AVG(p.fare) AS average_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_15(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_15"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT MAX(fare) AS max_amount FROM payments;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_16(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_16"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT MIN(fare) AS min_amount FROM payments;"

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_17(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_17"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.user_id, MAX(p.fare) AS max_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_18(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_18"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.user_id, MIN(p.fare) AS min_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.user_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_19(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_19"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.driver_id, MAX(p.fare) AS max_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task
    def select_20(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            function_name = "select_20"
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT o.driver_id, MIN(p.fare) AS min_amount
                            FROM orders o
                            JOIN payments p ON o.order_id = p.order_id
                            GROUP BY o.driver_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = f"{function_name} query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"{function_name} query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = f"No data found by {function_name}"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info(f"No data found by {function_name}")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = f"{function_name} query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_pod_5][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"{function_name} query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_pod_5\t'{sql0}'\t1\t{exe_time}\t1\n")