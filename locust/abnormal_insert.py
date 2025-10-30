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
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task(2)
    def insert_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO drivers (name, phone, license_number) VALUES (%s, %s, %s)"

                    # Generate random insert data
                    cursor.execute("SELECT * FROM drivers ORDER BY RAND() LIMIT 1")
                    result = cursor.fetchone()
                    name = result['name']
                    phone = result['phone']
                    license_number = result['license_number']
                    data = (name, phone, license_number)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Driver insertion failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Driver insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task(3)
    def insert_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO users (name, phone, email) VALUES (%s, %s, %s)"

                    # Generate random insert data
                    cursor.execute("SELECT * FROM users ORDER BY RAND() LIMIT 1")
                    result = cursor.fetchone()
                    name = result['name']
                    phone = result['phone']
                    email = result['email']
                    data = (name, phone, email)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "User insertion failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "User insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")

    # Repeated order insertion will not cause issues
    # @task(5)
    def insert_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO orders (user_id, driver_id, pickup_location, dropoff_location, status) VALUES (%s, %s, %s, %s, %s)"

                    # Generate random insert data
                    cursor.execute("SELECT * FROM orders ORDER BY RAND() LIMIT 1")
                    result = cursor.fetchone()
                    user_id = result['user_id']
                    driver_id = result['driver_id']
                    pickup_location = result['pickup_location']
                    dropoff_location = result['dropoff_location']
                    status = result['status']
                    data = (user_id, driver_id, pickup_location, dropoff_location, status)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Order insertion failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Order insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Order insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Order insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task(5)
    def insert_order_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO orders (user_id, driver_id, pickup_location, dropoff_location, status) VALUES (%s, %s, %s, %s, %s)"

                    # Generate random insert data
                    user_id = '1'
                    driver_id = '1'
                    address1 = fake.address()
                    address2 = fake.address()
                    while address1 == address2:
                        address2 = fake.address()
                    pickup_location = re.sub(r'\s+', ' ', address1).strip()
                    dropoff_location = re.sub(r'\s+', ' ', address2).strip()
                    status = random.choice(['pending', 'accepted', 'completed', 'cancelled'])
                    data = (user_id, driver_id, pickup_location, dropoff_location, status)

                    # Execute insert operation
                    sql0 = sql % data
                    begin_time = time.time()
                    cursor.execute(sql, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "Order insertion failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Order insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Order insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Order insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task(5)
    def insert_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO payments (order_id, fare, payment_method, status) VALUES (%s, %s, %s, %s)"

                    # Generate random data
                    cursor.execute("SELECT * FROM payments ORDER BY RAND() LIMIT 1")
                    result = cursor.fetchone()
                    order_id = result['order_id']
                    fare = result['fare']
                    payment_method = result['payment_method']
                    status = result['status']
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
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Payment insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Payment insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Payment insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")

    @task(5)
    def insert_payment_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database insert test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO payments (order_id, fare, payment_method, status) VALUES (%s, %s, %s, %s)"

                    # Generate random data
                    order_id = '1'
                    fare = round(random.uniform(10, 100), 2)
                    payment_method = random.choice(['credit_card', 'debit_card', 'cash'])
                    status = random.choice(['pending', 'completed', 'failed'])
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
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Payment insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Payment insertion successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Payment insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_insert][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tabnormal_insert\t'{sql0}'\t1\t{exe_time}\t1\n")