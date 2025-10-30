import os
import logging
import pymysql
from locust import HttpUser, between, task
from pymysql.cursors import DictCursor
from pymysql.err import MySQLError
import random
import string
from faker import Faker
import requests
from requests.exceptions import HTTPError
from datetime import datetime
from urllib3.exceptions import NameResolutionError
from concurrent.futures import ThreadPoolExecutor, as_completed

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

    # @task()
    def call_api(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file:
            # Execute database update test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n"
                )
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    # Call external API
                    response = requests.get(
                        "https://www.iqiyi.com/?vfm=f_588_wrb&fv=ac30238882b84c8c"
                    )
                    if response.status_code == 200:
                        now = datetime.now()
                        log = "API call successful"
                        file.write(
                            f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}]\n"
                        )
                        logger.info(f"API call successful")
                    else:
                        now = datetime.now()
                        log = "API call failed"
                        file.write(
                            f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n"
                        )
                        logger.error(f"API call failed")

                # Commit transaction
                self.db_conn.commit()
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "API call failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}]\n"
                )
                logger.error(f"API call failed: {e}")
                self.db_conn.rollback()
            except MySQLError as e:
                now = datetime.now()
                log = "API call failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}]\n"
                )
                logger.error(f"API call failed: {e}")
                self.db_conn.rollback()

    def call_api_0(self, task_id):
        try:
            response = requests.get(
                "https://www.iqiyi.com/?vfm=f_588_wrb&fv=ac30238882b84c8c"
            )
            if response.status_code == 200:
                now = datetime.now()
                log = f"Task {task_id}: API call successful"
                logger.info(f"API call successful")
                return f"[{now}][{self.node}][database_abnormal][abnormal_api][info][{log}]\n"
            else:
                now = datetime.now()
                log = f"Task {task_id}: API call failed"
                logger.error(f"Task {task_id} API call failed")
                return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n"
        except OSError as os_err:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {os_err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{os_err}]\n"
        except pymysql.err.OperationalError as e:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {os_err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{os_err}]\n"    
        except HTTPError as http_err:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {http_err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{http_err}]\n"
        except Exception as err:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{err}]\n"
        except NameResolutionError as err:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{err}]\n"
        except requests.exceptions.RequestException as err:
            now = datetime.now()
            log = f"Task {task_id}: API call failed"
            logger.error(f"Task {task_id} API call failed: {err}")
            return f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{err}]\n"

    @task()
    def parallel_api_calls(self):
        with open("/home/yyy/mysql/data/logs/logs.txt", "a") as file:
            # Execute database update test logic
            if self.db_conn is None:
                now = datetime.now()
                log = "Database connection not initialized"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}]\n"
                )
                logger.error("Database connection not initialized")
                return

            try:
                with self.db_conn.cursor() as cursor:
                    try:
                        with ThreadPoolExecutor(max_workers=100) as executor:
                            # Use list comprehension to generate multiple parallel tasks
                            futures = [
                                executor.submit(self.call_api_0, i) for i in range(90)
                            ]

                            results = []
                            for future in as_completed(futures):
                                result = future.result()
                                if result:
                                    results.append(result)
                                    file.write(result)
                    except OSError as os_err:
                        now = datetime.now()
                        log = "API call failed"
                        file.write(
                            f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{os_err}]\n"
                        )
                        logger.error(f"OSError: {os_err}")
                    except Exception as err:
                        now = datetime.now()
                        log = "API call failed"
                        file.write(
                            f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{err}]\n"
                        )
                        logger.error(f"API call failed: {err}")
            except OSError as os_err:
                now = datetime.now()
                log = "API call failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{os_err}]\n"
                )
                logger.error(f"OSError: {os_err}")
            except pymysql.err.OperationalError as e:
                now = datetime.now()
                log = "API call failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}]\n"
                )
                logger.error(f"API call failed: {e}")
            except MySQLError as e:
                now = datetime.now()
                log = "API call failed"
                file.write(
                    f"[{now}][{self.node}][database_abnormal][abnormal_api][error][{log}][{e}]\n"
                )
                logger.error(f"API call failed: {e}")
