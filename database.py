import os
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error as MySQLError
from dotenv import load_dotenv


load_dotenv()

HOST = os.getenv("DB_HOST", "127.0.0.1")
PORT = int(os.getenv("DB_PORT", "3306"))
USER = os.getenv("DB_USER", "root")
PASSWORD = os.getenv("DB_PASSWORD", "")
DATABASE = os.getenv("DB_NAME", "CRUD python")


class DatabaseError(Exception):
    pass


@contextmanager
def server_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host=HOST,
            port=PORT,
            user=USER,
            password=PASSWORD,
        )
        yield connection
    except MySQLError as error:
        raise DatabaseError(
            "Could not connect to MySQL. Check DB_HOST, DB_PORT, DB_USER, "
            "DB_PASSWORD, and make sure MySQL is running."
        ) from error
    finally:
        if connection is not None and connection.is_connected():
            connection.close()


@contextmanager
def database_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host=HOST,
            port=PORT,
            user=USER,
            password=PASSWORD,
            database=DATABASE,
            charset="utf8mb4",
        )
        yield connection
    except MySQLError as error:
        raise DatabaseError(
            "Could not connect to the MySQL database. Check the .env settings "
            "and make sure MySQL is running."
        ) from error
    finally:
        if connection is not None and connection.is_connected():
            connection.close()


def initialize_database():
    with server_connection() as connection:
        cursor = connection.cursor()
        database_name = DATABASE.replace("`", "``")
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{database_name}` "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )
        cursor.execute(f"USE `{database_name}`")
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                firstname VARCHAR(100) NOT NULL,
                lastname VARCHAR(100) NOT NULL,
                emailid VARCHAR(255) NOT NULL,
                password VARCHAR(255) NOT NULL,
                UNIQUE KEY unique_email (emailid)
            )
            """
        )
        connection.commit()
        cursor.close()


def get_users(search=None):
    sql = (
        "SELECT id, firstname, lastname, emailid FROM users "
        "WHERE firstname LIKE %s OR lastname LIKE %s OR emailid LIKE %s "
        "ORDER BY id DESC"
    )
    params = (f"%{search}%", f"%{search}%", f"%{search}%") if search else ("%%", "%%", "%%")

    with database_connection() as connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, params)
        users = cursor.fetchall()
        cursor.close()
        return users


def get_user(user_id):
    with database_connection() as connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, firstname, lastname, emailid FROM users WHERE id = %s",
            (user_id,),
        )
        user = cursor.fetchone()
        cursor.close()
        return user


def create_user(firstname, lastname, emailid, password):
    try:
        with database_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO users (firstname, lastname, emailid, password) "
                "VALUES (%s, %s, %s, %s)",
                (firstname, lastname, emailid, password),
            )
            connection.commit()
            user_id = cursor.lastrowid
            cursor.close()
            return get_user(user_id)
    except MySQLError as error:
        if error.errno == 1062:
            raise DatabaseError("This email address is already registered.") from error
        raise DatabaseError("Could not create user. Check the database logs.") from error


def update_user(user_id, firstname, lastname, emailid, password):
    try:
        with database_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE users SET firstname = %s, lastname = %s, "
                "emailid = %s, password = %s WHERE id = %s",
                (firstname, lastname, emailid, password, user_id),
            )
            connection.commit()
            affected = cursor.rowcount
            cursor.close()
            if affected == 0:
                return None
            return get_user(user_id)
    except MySQLError as error:
        if error.errno == 1062:
            raise DatabaseError("This email address is already registered.") from error
        raise DatabaseError("Could not update user. Check the database logs.") from error


def delete_user(user_id):
    with database_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        connection.commit()
        affected = cursor.rowcount
        cursor.close()
        return affected > 0
