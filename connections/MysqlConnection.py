import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()

def dbconnection():
    try:
        connection =  mysql.connector.connect(
        host=os.getenv("host"),
        port=os.getenv("sqlport"),
        user=os.getenv("user"),
        password=os.getenv("password")
        )

        if connection.is_connected():
            print("Mysql Database connected Successfully")
            return connection
    except Error as e:
        if e.errno == 1045:
            print("Access denied – check username/password")
        elif e.errno == 1049:
            print("Database does not exist")
        elif e.errno == 2003:
            print("MySQL server not reachable")
        else:
            print("MySQL Error:", e)

        return None
