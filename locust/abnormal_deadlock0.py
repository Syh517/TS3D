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
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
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
                    sql1 = "SELECT * FROM drivers WHERE driver_id = 4 FOR UPDATE;"
                    sql2 = "SELECT SLEEP(2)"
                    sql3 = "UPDATE drivers SET license_number = %s WHERE driver_id = 4"
                    sql4 = "UPDATE drivers SET license_number = %s WHERE driver_id = 5"

                    # Generate random update data
                    license1 = fake.license_plate()
                    license2 = fake.license_plate()

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t0\n")

                    begin_time = time.time()
                    cursor.execute(sql2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t0\n")

                    sql3_ = sql3 % license1
                    begin_time = time.time()
                    cursor.execute(sql3, license1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql3 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql3 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql3 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql3 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t0\n")

                    sql4_ = sql4 % license2
                    begin_time = time.time()
                    cursor.execute(sql4, license2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_1_sql4 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.error(f"update_1_sql4 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_1_sql4 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.info(f"update_1_sql4 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t0\n")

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

    @task(2)
    def update_2(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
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
                    sql1 = "SELECT * FROM drivers WHERE driver_id = 5 FOR UPDATE;"
                    sql2 = "SELECT SLEEP(2)"
                    sql3 = "UPDATE drivers SET license_number = %s WHERE driver_id = 5"
                    sql4 = "UPDATE drivers SET license_number = %s WHERE driver_id = 4"

                    # Generate random update data
                    license1 = fake.license_plate()
                    license2 = fake.license_plate()

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t0\n")

                    begin_time = time.time()
                    cursor.execute(sql2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t0\n")

                    sql3_ = sql3 % license1
                    begin_time = time.time()
                    cursor.execute(sql3, license1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql3 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql3 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql3 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql3 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t0\n")

                    sql4_ = sql4 % license2
                    begin_time = time.time()
                    cursor.execute(sql4, license2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_2_sql4 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.error(f"update_2_sql4 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_2_sql4 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.info(f"update_2_sql4 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t0\n")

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

    @task
    def update_3(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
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
                    sql1 = "SELECT * FROM users WHERE user_id = 2 FOR UPDATE;"
                    sql2 = "SELECT SLEEP(2)"
                    sql3 = "UPDATE users SET email = %s WHERE user_id = 2"
                    sql4 = "UPDATE users SET email = %s WHERE user_id = 3"

                    # Generate random update data
                    email1 = fake.email()
                    email2 = fake.email()

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_3_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.error(f"update_3_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_3_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.info(f"update_3_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t0\n")

                    begin_time = time.time()
                    cursor.execute(sql2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_3_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.error(f"update_3_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_3_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.info(f"update_3_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t0\n")

                    sql3_ = sql3 % email1
                    begin_time = time.time()
                    cursor.execute(sql3, email1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_3_sql3 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.error(f"update_3_sql3 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_3_sql3 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.info(f"update_3_sql3 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t0\n")

                    sql4_ = sql4 % email2
                    begin_time = time.time()
                    cursor.execute(sql4, email2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_3_sql4 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.error(f"update_3_sql4 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_3_sql4 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.info(f"update_3_sql4 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t0\n")

                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "update_3 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_3 update failed: {e}")
                self.db_conn.rollback()
            except MySQLError as e:
                now = datetime.now()
                log = "update_3 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_3 update failed: {e}")
                self.db_conn.rollback()

    @task(2)
    def update_4(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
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
                    sql1 = "SELECT * FROM users WHERE user_id = 3 FOR UPDATE;"
                    sql2 = "SELECT SLEEP(2)"
                    sql3 = "UPDATE users SET email = %s WHERE user_id = 3"
                    sql4 = "UPDATE users SET email = %s WHERE user_id = 2"

                    # Generate random update data
                    email1 = fake.email()
                    email2 = fake.email()

                    # Execute update operations
                    begin_time = time.time()
                    cursor.execute(sql1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_4_sql1 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.error(f"update_4_sql1 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_4_sql1 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql1}][response time:{exe_time}]\n")
                        logger.info(f"update_4_sql1 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql1}'\t1\t{exe_time}\t0\n")

                    begin_time = time.time()
                    cursor.execute(sql2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_4_sql2 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.error(f"update_4_sql2 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_4_sql2 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql2}][response time:{exe_time}]\n")
                        logger.info(f"update_4_sql2 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql2}'\t1\t{exe_time}\t0\n")

                    sql3_ = sql3 % email1
                    begin_time = time.time()
                    cursor.execute(sql3, email1)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_4_sql3 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.error(f"update_4_sql3 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_4_sql3 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql3_}][response time:{exe_time}]\n")
                        logger.info(f"update_4_sql3 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql3_}'\t1\t{exe_time}\t0\n")

                    sql4_ = sql4 % email2
                    begin_time = time.time()
                    cursor.execute(sql4, email2)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    if cursor.rowcount == 0:
                        now = datetime.now()
                        log = "update_4_sql4 execution failed"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.error(f"update_4_sql4 execution failed")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t1\n")
                    else:
                        now = datetime.now()
                        log = "update_4_sql4 execution successful"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][info][{log}][{sql4_}][response time:{exe_time}]\n")
                        logger.info(f"update_4_sql4 execution successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_deadlock\t'{sql4_}'\t1\t{exe_time}\t0\n")

                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "update_4 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_4 update failed: {e}")
                self.db_conn.rollback()
            except MySQLError as e:
                now = datetime.now()
                log = "update_4 update failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_deadlock][error][{log}][{e}]\n")
                logger.error(f"update_4 update failed: {e}")
                self.db_conn.rollback()