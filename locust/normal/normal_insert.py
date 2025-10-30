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
        if hasattr(self, "db_conn") and self.db_conn is not None:
            self.db_conn.close()

    def get_config(self, key, default):
        return os.getenv(key, default)

    def create_db_connection(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file:
            try:
                conn = pymysql.connect(
                    host=self.get_config("DB_HOST", "172.18.0.2"),
                    port=int(self.get_config("DB_PORT", 31280)),
                    user=self.get_config("DB_USER", "root"),
                    password=self.get_config("DB_PASSWORD", ""),
                    database="taxi",
                    charset="utf8mb4",
                    cursorclass=DictCursor,
                )
                now = datetime.now()
                log = "Database connection successful"
                file.write(f"[{now}][{self.node}][normal_insert][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][normal_insert][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task()
    def insert_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open(
            "/home/yyy/mysql/data/logs/sqls.txt", "a"
        ) as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO drivers (name, phone, license_number) VALUES (%s, %s, %s)"

                    # Generate random insert data
                    drivername = fake.name()
                    phone = fake.phone_number()
                    license_number = fake.license_plate()
                    data = (drivername, phone, license_number)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Driver insertion failed"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.error(f"Driver insertion failed: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                        )
                    else:
                        now = datetime.now()
                        log = "Driver insertion successful"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][info][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.info(f"Driver insertion successful: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t0\n"
                        )
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )

    @task()
    def insert_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open(
            "/home/yyy/mysql/data/logs/sqls.txt", "a"
        ) as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO users (name, phone, email) VALUES (%s, %s, %s)"

                    # Generate random insert data
                    username = fake.name()
                    phone = fake.phone_number()
                    email = fake.email()
                    data = (username, phone, email)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "User insertion failed"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.error(f"User insertion failed: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                        )
                    else:
                        now = datetime.now()
                        log = "User insertion successful"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][info][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.info(f"User insertion successful: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t0\n"
                        )
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )

    @task()
    def insert_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open(
            "/home/yyy/mysql/data/logs/sqls.txt", "a"
        ) as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO orders (user_id, driver_id, pickup_location, dropoff_location, status) VALUES (%s, %s, %s, %s, %s)"

                    # Get random user_id and driver_id
                    begin_time = time.time()
                    cursor.execute("SELECT user_id FROM users ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No user data found"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n"
                        )
                        logger.error("No user data found")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n"
                        )
                        return
                    user_id = cursor.fetchone()["user_id"]

                    begin_time = time.time()
                    cursor.execute(
                        "SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1"
                    )
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n"
                        )
                        logger.error("No driver data found")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n"
                        )
                        return
                    driver_id = cursor.fetchone()["driver_id"]

                    # Generate random insert data
                    address1 = fake.address()
                    address2 = fake.address()
                    while address1 == address2:
                        address2 = fake.address()
                    pickup_location = re.sub(r"\s+", " ", address1).strip()
                    dropoff_location = re.sub(r"\s+", " ", address2).strip()
                    status = random.choice(
                        ["pending", "accepted", "completed", "cancelled"]
                    )
                    data = (
                        user_id,
                        driver_id,
                        pickup_location,
                        dropoff_location,
                        status,
                    )

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Order insertion failed"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.error(f"Order insertion failed: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                        )
                    else:
                        now = datetime.now()
                        log = "Order insertion successful"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][info][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.info(f"Order insertion successful: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t0\n"
                        )
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )

    @task()
    def insert_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open(
            "/home/yyy/mysql/data/logs/sqls.txt", "a"
        ) as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO payments (order_id, fare, payment_method, status) VALUES (%s, %s, %s, %s)"

                    # Get random order_id
                    begin_time = time.time()
                    cursor.execute(
                        "SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1"
                    )
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n"
                        )
                        logger.error("No order data found")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n"
                        )
                        return
                    order_id = cursor.fetchone()["order_id"]

                    # Generate random data
                    fare = round(random.uniform(10, 100), 2)
                    payment_method = random.choice(
                        ["credit_card", "debit_card", "cash"]
                    )
                    status = random.choice(["pending", "completed", "failed"])
                    data = (order_id, fare, payment_method, status)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Payment insertion failed"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][error][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.error(f"Payment insertion failed: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                        )
                    else:
                        now = datetime.now()
                        log = "Payment insertion successful"
                        file.write(
                            f"[{now}][{self.node}][normal_insert][info][{log}][{sql0}][response time:{exe_time}]\n"
                        )
                        logger.info(f"Payment insertion successful: {data}")
                        file2.write(
                            f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t0\n"
                        )
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(
                    f"[{now}][{self.node}][normal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n"
                )
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(
                    f"{now}\t{self.node}\tnormal_insert\t'{sql0}'\t0\t{exe_time}\t1\n"
                )
