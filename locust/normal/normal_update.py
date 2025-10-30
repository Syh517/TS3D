import os
import logging
import pymysql
from locust import HttpUser, between, task
from pymysql.cursors import DictCursor
from pymysql.err import MySQLError
import random
import string
from faker import Faker
from datetime import datetime
import re
import time

fake = Faker()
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
        self.node = "10.244.0.16:3306"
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
                    port=int(self.get_config("DB_PORT", 31280)),
                    user=self.get_config("DB_USER", "root"),
                    password=self.get_config("DB_PASSWORD", ""),
                    database="taxi",
                    charset="utf8mb4",
                    cursorclass=DictCursor
                )
                now = datetime.now()
                log = "Database connection successful"
                file.write(f"[{now}][{self.node}][normal_update][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task()
    def update_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for updating data
                    sql = "UPDATE drivers SET license_number = %s WHERE driver_id = %s"

                    # Generate random update data
                    begin_time = time.time()
                    cursor.execute("SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    driver_id = cursor.fetchone()['driver_id']
                    license_number = fake.license_plate()
                    data = (license_number, driver_id)

                    # Execute update operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"Driver update failed: Please set different information for user {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver update failed: Please set different information for user {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Driver update successful: driver_id is {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_update][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver update successful: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")



    @task()
    def update_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for updating data
                    sql = "UPDATE users SET email = %s WHERE user_id = %s"

                    # Generate random update data
                    begin_time = time.time()
                    cursor.execute("SELECT user_id FROM users ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No user data found"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    user_id = cursor.fetchone()['user_id']
                    email = fake.email()
                    data = (email, user_id)

                    # Execute update operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"User update failed: Please set different information for user {user_id}"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User update failed: Please set different information for user {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"User update successful: user_id is {user_id}"
                        file.write(f"[{now}][{self.node}][normal_update][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User update successful: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")



    @task()
    def update_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for updating data
                    sql = "UPDATE orders SET status = %s WHERE order_id = %s"

                    # Generate random update data
                    begin_time = time.time()
                    cursor.execute("SELECT order_id, status FROM orders ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][SELECT order_id, status FROM orders ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'SELECT order_id, status FROM orders ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    result_0 = cursor.fetchone()  # This function can only be called once
                    order_id = result_0['order_id']
                    status = result_0['status']
                    data0 = (status, order_id)
                    sql0 = sql % data0

                    if status != 'completed' and status != 'cancelled':
                        if status == 'pending':
                            status = 'accepted'
                        elif status == 'accepted':
                            status = random.choice(['completed', 'cancelled'])

                        data = (status, order_id)

                        # Execute update operation
                        sql0 = sql % data
                        begin_time = time.time()
                        cursor.execute(sql, data)
                        end_time = time.time()
                        exe_time = end_time - begin_time
                        if cursor.rowcount == 0:
                            now = datetime.now()
                            log = f"Order update failed: No data found for order_id {order_id}"
                            file.write(f"[{now}][{self.node}][normal_update][error][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.error(f"Order update failed: No data found for order_id {order_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
                        else:
                            now = datetime.now()
                            log = f"Order update successful: order_id is {order_id}"
                            file.write(f"[{now}][{self.node}][normal_update][info][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.info(f"Order update successful: order_id is {order_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")



    @task(1)
    def update_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for updating data
                    sql = "UPDATE payments SET status = %s WHERE payment_id = %s"

                    # Generate random update data
                    begin_time = time.time()
                    cursor.execute("SELECT payment_id, status FROM payments ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No payment data found"
                        file.write(f"[{now}][{self.node}][normal_update][error][{log}][SELECT payment_id, status FROM payments ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No payment data found")
                        file2.write(f"{now}\t{self.node}\tnormal_update\t'SELECT payment_id, status FROM payments ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    result_0 = cursor.fetchone()  # This function can only be called once
                    payment_id = result_0['payment_id']
                    status = result_0['status']
                    data0 = (status, payment_id)
                    sql0 = sql % data0

                    if status == 'pending':
                        status = random.choice(['completed', 'failed'])

                        data = (status, payment_id)

                        # Execute update operation
                        sql0 = sql % data
                        begin_time = time.time()
                        cursor.execute(sql, data)
                        end_time = time.time()
                        exe_time = end_time - begin_time
                        if cursor.rowcount == 0:
                            now = datetime.now()
                            log = f"Payment update failed: No data found for payment_id {payment_id}"
                            file.write(f"[{now}][{self.node}][normal_update][error][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.error(f"Payment update failed: No data found for payment_id {payment_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
                        else:
                            now = datetime.now()
                            log = f"Payment update successful: payment_id is {payment_id}"
                            file.write(f"[{now}][{self.node}][normal_update][info][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.info(f"Payment update successful: {status}, {payment_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment update failed"
                file.write(f"[{now}][{self.node}][normal_update][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_update\t'{sql0}'\t0\t{exe_time}\t1\n")

