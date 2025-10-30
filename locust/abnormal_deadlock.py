import os
import logging
import pymysql
from locust import HttpUser, User, task, between, events
from pymysql.cursors import DictCursor
from pymysql.err import MySQLError
import random
import string
from faker import Faker
from datetime import datetime
import time
import threading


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
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}]\n")
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"Database connection failed: {e}")
                return None

    @task
    def update_1(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open("/home/yyy/mysql/data/logs/sqls.txt", "a") as file2:
            # Execute database update test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statements for updating data
                    sql_user = "SELECT user_id FROM users limit 1;"
                    sql_driver = "SELECT driver_id FROM drivers limit 1;"
                    sql1 = "SELECT name FROM users WHERE user_id = %s FOR UPDATE;"
                    sql2 = "UPDATE drivers SET license_number = %s WHERE driver_id = %s"

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql_user)
                    results = cursor.fetchall()
                    user_ids = [row["user_id"] for row in results]
                    end_time = time.time()
                    exe_time = end_time - begin_time

                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql_user execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql_user}][response time:{exe_time}]\n")
                        logger.error(f"update_1_user execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_user}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql_user execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql_user}][response time:{exe_time}]\n"
                        )
                        logger.info(f"update_1_sql_user execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_user}'\t1\t{exe_time}\t0\n")

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql_driver)
                    results = cursor.fetchall()
                    driver_ids = [row["driver_id"] for row in results]
                    end_time = time.time()
                    exe_time = end_time - begin_time

                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql_driver execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql_driver}][response time:{exe_time}]\n")
                        logger.error(f"update_1_driver execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_driver}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql_driver execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql_driver}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql_driver execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_driver}'\t1\t{exe_time}\t0\n")

                    # Generate random update data
                    license = fake.license_plate()
                    user_id = random.choice(user_ids)
                    driver_id = random.choice(driver_ids)

                    # Execute update operations
                    sql1_ = sql1 % user_id
                    begin_time = time.time()
                    cursor.execute(sql1, user_id)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1_}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1_}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1_}'\t1\t{exe_time}\t0\n")

                    data = (license, driver_id)
                    sql2_ = sql2 % data
                    begin_time = time.time()
                    cursor.execute(sql2, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2_}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2_}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2_}'\t1\t{exe_time}\t0\n")

                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "update_1 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_1 update failed: {e}")
                self.db_conn.rollback()
            except MySQLError as e:
                now = datetime.now()
                log = "update_1 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_1 update failed: {e}")
                self.db_conn.rollback()
            except Exception as e:
                now = datetime.now()
                log = "update_1 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_1 update failed: {e}")
                self.db_conn.rollback()

    @task(2)
    def update_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file, open(
            "/home/yyy/mysql/data/logs/sqls.txt", "a"
        ) as file2:
            # Execute database update test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}]\n")
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # SQL statements for updating data
                    sql_user = "SELECT user_id FROM users limit 1;"
                    sql_driver = "SELECT driver_id FROM drivers limit 1;"
                    sql2 = "UPDATE drivers SET license_number = %s WHERE driver_id = %s"
                    sql1 = "SELECT name FROM users WHERE user_id = %s FOR UPDATE;"

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql_user)
                    results = cursor.fetchall()
                    user_ids = [row["user_id"] for row in results]
                    end_time = time.time()
                    exe_time = end_time - begin_time

                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql_user execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql_user}][response time:{exe_time}]\n")
                        logger.error(f"update_2_user execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_user}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql_user execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql_user}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql_user execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_user}'\t1\t{exe_time}\t0\n")

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql_driver)
                    results = cursor.fetchall()
                    driver_ids = [row["driver_id"] for row in results]
                    end_time = time.time()
                    exe_time = end_time - begin_time

                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql_driver execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql_driver}][response time:{exe_time}]\n")
                        logger.error(f"update_2_driver execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_driver}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql_driver execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql_driver}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql_driver execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql_driver}'\t1\t{exe_time}\t0\n")

                    # Generate random update data
                    license = fake.license_plate()
                    user_id = random.choice(user_ids)
                    driver_id = random.choice(driver_ids)

                    data = (license, driver_id)
                    sql2_ = sql2 % data
                    begin_time = time.time()
                    cursor.execute(sql2, data)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2_}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2_}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2_}'\t1\t{exe_time}\t0\n")

                    # Execute update operations
                    sql1_ = sql1 % user_id
                    begin_time = time.time()
                    cursor.execute(sql1, user_id)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1_}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1_}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1_}'\t1\t{exe_time}\t0\n")

                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "update_2 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_2 update failed: {e}")
                self.db_conn.rollback()
            except MySQLError as e:
                now = datetime.now()
                log = "update_2 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_2 update failed: {e}")
                self.db_conn.rollback()
            except Exception as e:
                now = datetime.now()
                log = "update_2 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_2 update failed: {e}")
                self.db_conn.rollback()
