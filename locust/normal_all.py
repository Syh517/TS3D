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
                file.write(f"[{now}][{self.node}][normal_all][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task(2)
    def insert_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Driver insertion successful"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def update_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver update failed: Please set different information for user {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Driver update successful: driver_id is {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver update successful: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def delete_driver(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Driver deletion failed: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Driver deletion successful: driver_id is {driver_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Driver deletion successful: driver_id is {driver_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Driver deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(2)
    def insert_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "User insertion successful"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def update_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User update failed: Please set different information for user {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"User update successful: user_id is {user_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User update successful: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"User update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def delete_user(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"User deletion failed: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"User deletion successful: user_id is {user_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"User deletion successful: user_id is {user_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}]\n")
                logger.error(f"User deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}]\n")
                logger.error(f"User deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(2)
    def insert_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT user_id FROM users ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT user_id FROM users ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    user_id = cursor.fetchone()['user_id']

                    begin_time = time.time()
                    cursor.execute("SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT driver_id FROM drivers ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    driver_id = cursor.fetchone()['driver_id']

                    # Generate random insert data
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Order insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Order insertion successful"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Order insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def update_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT order_id, status FROM orders ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT order_id, status FROM orders ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                            file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.error(f"Order update failed: No data found for order_id {order_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                        else:
                            now = datetime.now()
                            log = f"Order update successful: order_id is {order_id}"
                            file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.info(f"Order update successful: order_id is {order_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def delete_order(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT order_id FROM orders ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT order_id FROM orders ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Order deletion failed: order_id is {order_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Order deletion successful: order_id is {order_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Order deletion successful: order_id is {order_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Order deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(2)
    def insert_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for inserting data
                    sql = "INSERT INTO payments (order_id, fare, payment_method, status) VALUES (%s, %s, %s, %s)"

                    # Get random order_id
                    begin_time = time.time()
                    cursor.execute("SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1")
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT order_id FROM orders WHERE status = 'completed' ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
                        return
                    order_id = cursor.fetchone()['order_id']

                    # Generate random data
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Payment insertion failed: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "Payment insertion successful"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Payment insertion successful: {data}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment insertion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment insertion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def update_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT payment_id, status FROM payments ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No payment data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT payment_id, status FROM payments ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                            file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.error(f"Payment update failed: No data found for payment_id {payment_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                        else:
                            now = datetime.now()
                            log = f"Payment update successful: payment_id is {payment_id}"
                            file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                            logger.info(f"Payment update successful: {status}, {payment_id}")
                            file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment update failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment update failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(1)
    def delete_payment(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][SELECT payment_id FROM payments ORDER BY RAND() LIMIT 1][{return_null}][response time:{exe_time}]\n")
                        logger.error("No payment data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'SELECT payment_id FROM payments ORDER BY RAND() LIMIT 1'\t0\t{exe_time}\t0\n")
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
                        file.write(f"[{now}][{self.node}][normal_all][error][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.error(f"Payment deletion failed: payment_id is {payment_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = f"Payment deletion successful: payment_id is {payment_id}"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql0}][response time:{exe_time}]\n")
                        logger.info(f"Payment deletion successful: payment_id is {payment_id}")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t0\n")
                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment deletion failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql0}][response time:{exe_time}]\n")
                logger.error(f"Payment deletion failed: {e}")
                self.db_conn.rollback()
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql0}'\t0\t{exe_time}\t1\n")

    @task(5)
    def select_drivers(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for querying data
                    sql = "SELECT driver_id, phone FROM drivers WHERE name LIKE '%David%'"
                    # Execute query operation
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

                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Driver data query successful")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No driver data found"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No driver data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
            except OSError as os_err:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{os_err}][{sql}][response time:{exe_time}]\n")
                logger.error(f"OSError: {os_err}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Driver data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Driver data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Driver data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")

    @task(5)
    def select_users(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for querying data
                    sql = "SELECT user_id, phone FROM users WHERE name LIKE '%David%'"
                    # Execute query operation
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

                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"User data query successful")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No user data found"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No user data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
            except OSError as os_err:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{os_err}][{sql}][response time:{exe_time}]\n")
                logger.error(f"OSError: {os_err}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"User data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "User data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"User data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")

    @task(5)
    def select_orders(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for querying data
                    sql = "SELECT order_id, pickup_location, dropoff_location FROM orders WHERE status = 'completed'"
                    # Execute query operation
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

                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Order data query successful")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No order data found"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No order data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
            except OSError as os_err:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{os_err}][{sql}][response time:{exe_time}]\n")
                logger.error(f"OSError: {os_err}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Order data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Order data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Order data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")

    @task(5)
    def select_payments(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statement for querying data
                    sql = "SELECT payment_id, fare, payment_method FROM payments WHERE status = 'completed'"
                    # Execute query operation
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

                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"Payment data query successful")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No payment data found"
                        file.write(f"[{now}][{self.node}][normal_all][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No payment data found")
                        file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t0\n")
            except OSError as os_err:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{os_err}][{sql}][response time:{exe_time}]\n")
                logger.error(f"OSError: {os_err}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Payment data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "Payment data query failed"
                file.write(f"[{now}][{self.node}][normal_all][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"Payment data query failed: {e}")
                file2.write(f"{now}\t{self.node}\tnormal_all\t'{sql}'\t0\t{exe_time}\t1\n")