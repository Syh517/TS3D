import os
import logging
import pymysql
from locust import HttpUser, between, task
from pymysql.cursors import DictCursor
from pymysql.err import MySQLError
import random
import string
import requests
from requests.exceptions import HTTPError
from datetime import datetime
from urllib3.exceptions import NameResolutionError
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

limit = 3
return_null = "return null"

frequency = 100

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
        if hasattr(self, "db_conn") and self.db_conn is not None:
            self.db_conn.close()

    def get_config(self, key, default):
        return os.getenv(key, default)

    def create_db_connection(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file:
            try:
                conn = pymysql.connect(
                    host=self.get_config("DB_HOST", "172.18.0.2"),
                    port=int(self.get_config("DB_PORT", 30007)),
                    user=self.get_config("DB_USER", "root"),
                    password=self.get_config("DB_PASSWORD", ""),
                    database="taxi",
                    charset="utf8mb4",
                    cursorclass=DictCursor,
                )
                now = datetime.now()
                log = "Database connection successful"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}]\n"
                )
                logger.info("Database connection successful")
                return conn
            except MySQLError as e:
                now = datetime.now()
                log = "Database connection failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}]\n"
                )
                logger.error(f"Database connection failed: {e}")
                return None


    def call_external_database(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            try:
                with self.db_conn.cursor() as cursor:
                    # SQL query to fetch data
                    sql = "SELECT * FROM first.users"
                    # Execute the query
                    begin_time = time.time()
                    cursor.execute(sql)
                    end_time = time.time()
                    exe_time = end_time - begin_time
                    result = cursor.fetchall()
                    if result:
                        now = datetime.now()
                        log = "User data query of external database is successful"

                        formatted_results = [f"Displaying top {limit} results:", ]
                        for i, row in enumerate(result[:limit], start=1):
                            formatted_row = f"Result {i}: {row}"
                            formatted_results.append(formatted_row)
                        results_string = " ".join(formatted_results)

                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
                        logger.info(f"User data query of external database is successful")
                        file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t0\n")
                    else:
                        now = datetime.now()
                        log = "No user data in external database found"
                        file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
                        logger.info("No user data in external database found")
                        file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t0\n")             
            except pymysql.err.OperationalError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "External database API call failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"External database API call failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t1\n")
            except MySQLError as e:
                end_time = time.time()
                exe_time = end_time - begin_time
                now = datetime.now()
                log = "External database API call failed"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
                logger.error(f"External database API call failed: {e}")
                file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t1\n")

    @task()
    def call_api(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
            # Execute database query test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n")
                logger.error("Database connection not initialized")
                return
        for _ in range(frequency):
            self.call_external_database()


    

    # @task()
    # def call_api(self):
    #     with open("/home/yyy/mysql/data/logs/logs.txt", 'a') as file, open("/home/yyy/mysql/data/logs/sqls.txt", 'a') as file2:
    #         # Execute database query test logic
    #         if self.db_conn is None:
    #             now = datetime.now()
    #             log = "Database connection not initialized"
    #             file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n")
    #             logger.error("Database connection not initialized")
    #             return

    #         try:
    #             with self.db_conn.cursor() as cursor:
    #                 # SQL query to fetch data
    #                 sql = "SELECT * FROM first.users"
    #                 # Execute the query
    #                 begin_time = time.time()
    #                 cursor.execute(sql)
    #                 end_time = time.time()
    #                 exe_time = end_time - begin_time
    #                 result = cursor.fetchall()
    #                 if result:
    #                     now = datetime.now()
    #                     log = "User data query of external database is successful"

    #                     formatted_results = [f"Displaying top {limit} results:", ]
    #                     for i, row in enumerate(result[:limit], start=1):
    #                         formatted_row = f"Result {i}: {row}"
    #                         formatted_results.append(formatted_row)
    #                     results_string = " ".join(formatted_results)

    #                     file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}][{sql}][{results_string}][response time:{exe_time}]\n")
    #                     logger.info(f"User data query of external database is successful")
    #                     file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t0\n")
    #                 else:
    #                     now = datetime.now()
    #                     log = "No user data in external database found"
    #                     file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}][{sql}][{return_null}][response time:{exe_time}]\n")
    #                     logger.info("No user data in external database found")
    #                     file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t0\n")             
    #         except pymysql.err.OperationalError as e:
    #             end_time = time.time()
    #             exe_time = end_time - begin_time
    #             now = datetime.now()
    #             log = "External database API call failed"
    #             file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
    #             logger.error(f"External database API call failed: {e}")
    #             file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t1\n")
    #         except MySQLError as e:
    #             end_time = time.time()
    #             exe_time = end_time - begin_time
    #             now = datetime.now()
    #             log = "External database API call failed"
    #             file.write(f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}][{sql}][response time:{exe_time}]\n")
    #             logger.error(f"External database API call failed: {e}")
    #             file2.write(f"{now}\t{self.node}\tabnormal_api\t'{sql}'\t1\t{exe_time}\t1\n")
            

