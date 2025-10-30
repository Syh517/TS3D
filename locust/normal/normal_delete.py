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
                file.write(f"[{now}][{self.node}][normal_delete][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None


    @task()
    def delete_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for deleting data
                    sql = "DELETE FROM drivers WHERE driver_id = %s"

                    # Generate random delete data
                    begin_time = time.time()
                    cursor.execute("SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    driver_id = cursor.fetchone()['driver_id']
                    data = (driver_id,)

                    # Execute delete operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"Driver deletion failed: driver_id is {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver deletion failed: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Driver deletion successful: driver_id is {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver deletion successful: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")


    @task()
    def delete_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for deleting data
                    sql = "DELETE FROM users WHERE user_id = %s"

                    # Generate random delete data
                    begin_time = time.time()
                    cursor.execute("SELECT user_id FROM users ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No user data found"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    user_id = cursor.fetchone()['user_id']
                    data = (user_id,)

                    # Execute delete operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"User deletion failed: user_id is {user_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User deletion failed: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"User deletion successful: user_id is {user_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User deletion successful: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}]\n")
                logger.error(f"User deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}]\n")
                logger.error(f"User deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")


    @task()
    def delete_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for deleting data
                    sql = "DELETE FROM orders WHERE order_id = %s"

                    # Generate random delete data
                    begin_time = time.time()
                    cursor.execute("SELECT order_id FROM orders ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][SELECT order_id FROM orders ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'SELECT order_id FROM orders ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    order_id = cursor.fetchone()['order_id']
                    data = (order_id,)

                    # Execute delete operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"Order deletion failed: order_id is {order_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Order deletion failed: order_id is {order_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Order deletion successful: order_id is {order_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Order deletion successful: order_id is {order_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")


    @task()
    def delete_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for deleting data
                    sql = "DELETE FROM payments WHERE payment_id = %s"

                    # Generate random delete data
                    begin_time = time.time()
                    cursor.execute("SELECT payment_id FROM payments ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No payment data found"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][SELECT payment_id FROM payments ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No payment data found")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'SELECT payment_id FROM payments ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    payment_id = cursor.fetchone()['payment_id']
                    data = (payment_id,)

                    # Execute delete operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = f"Payment deletion failed: payment_id is {payment_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Payment deletion failed: payment_id is {payment_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Payment deletion successful: payment_id is {payment_id}"
                        file.write(f"[{now}][{self.node}][normal_delete][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Payment deletion successful: payment_id is {payment_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment deletion failed"
                file.write(f"[{now}][{self.node}][normal_delete][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_delete\t'{sql0}'\t0\t{exe_time}\t1\n")
