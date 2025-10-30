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

limit = 3
return_null = "return null"

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MyUser(HttpUser):
    wait_time = between(1, 2)
    host = "http://example.com"  # Specify the base host

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def on_start(self):
        # Initialize database connection
        self.node = "172.18.0.2:30007"
        self.db_conn = self.create_db_connection()

    def on_stop(self):
        # Close the database connection at the end of the user lifecycle
        if hasattr(self, 'db_conn') and self.db_conn is not None:
            self.db_conn.close()

    def get_config(self, key, default):
        return os.getenv(key, default)

    def create_db_connection(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file:
            try:
                conn = pymysql.connect(
                    host=self.get_config("DB_HOST", "172.18.0.2"),
                    port=int(self.get_config("DB_PORT", 30007)),
                    user=self.get_config("DB_USER", "root"),
                    password=self.get_config("DB_PASSWORD", ""),
                    database="taxi",
                    charset="utf8mb4",
                    cursorclass=DictCursor
                )
                now = datetime.now()
                log = "Database connection successful"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task
    def select_drivers(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT * FROM drivers"
                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "Driver data query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Driver data query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No driver data found")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Driver data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Driver data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_users(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT * FROM users"
                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "User data query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"User data query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No user data found"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No user data found")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"User data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"User data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_orders(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT * FROM orders"
                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "Order data query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Order data query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No order data found")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Order data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Order data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")

    @task
    def select_payments(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT * FROM payments"
                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "Payment data query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Payment data query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No payment data found"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No payment data found")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Payment data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment data query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Payment data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql}'\t1\t{exe_time}\t1\n")

    # Large table join query: Query all completed orders' details, including user name, driver name, order status, and payment status
    @task
    def select_1(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT
                                u.name AS user_name,
                                d.name AS driver_name,
                                o.status AS order_status,
                                p.status AS payment_status
                            FROM 
                                orders o
                            JOIN 
                                users u ON o.user_id = u.user_id
                            JOIN 
                                drivers d ON o.driver_id = d.driver_id
                            JOIN 
                                payments p ON o.order_id = p.order_id
                            WHERE 
                                o.status = 'completed';'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_1 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_1 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_1"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_1")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_1 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_1 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_1 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_1 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Subquery: Query all failed payment orders and display order details, including user name, driver name, order status, and payment status
    @task
    def select_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                u.name AS user_name,
                                d.name AS driver_name,
                                o.status AS order_status,
                                p.status AS payment_status
                            FROM 
                                orders o
                            JOIN 
                                users u ON o.user_id = u.user_id
                            JOIN 
                                drivers d ON o.driver_id = d.driver_id
                            JOIN 
                                payments p ON o.order_id = p.order_id
                            WHERE 
                                p.status = 'failed';'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_2 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_2 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_2"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_2")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_2 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_2 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_2 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_2 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Multi-table join query: Query all users' order history, including user name, order ID, driver name, order status, and payment status
    @task
    def select_3(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                u.name AS user_name,
                                o.order_id,
                                d.name AS driver_name,
                                o.status AS order_status,
                                p.status AS payment_status
                            FROM 
                                users u
                            LEFT JOIN 
                                orders o ON u.user_id = o.user_id
                            LEFT JOIN 
                                drivers d ON o.driver_id = d.driver_id
                            LEFT JOIN 
                                payments p ON o.order_id = p.order_id
                            ORDER BY 
                                u.user_id, o.order_id;'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_3 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_3 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_3"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_3")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_3 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_3 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_3 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_3 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Nested query: Query all orders with a fare greater than the average fare, and display order details, including user name, driver name, order status, and payment status
    @task
    def select_4(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                u.name AS user_name,
                                d.name AS driver_name,
                                o.status AS order_status,
                                p.status AS payment_status
                            FROM 
                                orders o
                            JOIN 
                                users u ON o.user_id = u.user_id
                            JOIN 
                                drivers d ON o.driver_id = d.driver_id
                            JOIN 
                                payments p ON o.order_id = p.order_id
                            WHERE 
                                p.fare > (SELECT AVG(fare) FROM payments);'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_4 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_4 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_4"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_4")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_4 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_4 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_4 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_4 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Complex nested query: Query all users who have at least one failed payment order, and display user details, including user name, phone, and email
    @task
    def select_5(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                u.name,
                                u.phone,
                                u.email
                            FROM 
                                users u
                            WHERE 
                                EXISTS (
                                    SELECT 1
                                    FROM 
                                        orders o
                                    JOIN 
                                        payments p ON o.order_id = p.order_id
                                    WHERE 
                                        o.user_id = u.user_id
                                        AND p.status = 'failed'
                                );'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_5 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_5 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_5"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_5")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_5 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_5 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_5 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_5 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Multi-table join and subquery: Query all drivers who have at least one order with a fare greater than 100, and display driver details, including driver name, phone, and license number
    @task
    def select_6(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                d.name,
                                d.phone,
                                d.license_number
                            FROM 
                                drivers d
                            WHERE 
                                EXISTS (
                                    SELECT 1
                                    FROM 
                                        orders o
                                    JOIN 
                                        payments p ON o.order_id = p.order_id
                                    WHERE 
                                        o.driver_id = d.driver_id
                                        AND p.fare > 100
                                );'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_6 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_6 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_6"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_6")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_6 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_6 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_6 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_6 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Complex condition query: Query all orders where both user and driver names contain a specific string, and display order details
    @task
    def select_7(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = '''SELECT 
                                u.name AS user_name,
                                d.name AS driver_name,
                                o.status AS order_status,
                                p.status AS payment_status
                            FROM 
                                orders o
                            JOIN 
                                users u ON o.user_id = u.user_id
                            JOIN 
                                drivers d ON o.driver_id = d.driver_id
                            JOIN 
                                payments p ON o.order_id = p.order_id
                            WHERE 
                                u.name LIKE '%John%'
                                AND d.name LIKE '%John%';'''
                    sql0 = re.sub(r'\s+', ' ', sql).strip()

                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "select_7 query successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"select_7 query successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No data found by select_7"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][info][{log}][{sql0}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No data found by select_7")
                        file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t0\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_7 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_7 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "select_7 query failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_select_1][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"select_7 query failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_select_1\t'{sql0}'\t1\t{exe_time}\t1\n")