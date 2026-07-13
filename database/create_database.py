import os
import mysql.connector
from dotenv import load_dotenv
#load variables from mysql
load_dotenv()

def create_database():
    
    conn = mysql.connector.connect(
        host = os.getenv("MYSQL_HOST"),
        port = int(os.getenv("MYSQL_PORT",3306)),
        user = os.getenv("MYSQL_USER"),
        password = os.getenv("MYSQL_PASSWORD")
    )
    cursor = conn.cursor()
    database_name = os.getenv("MYSQL_DATABASE")
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
    print(f"Database '{database_name}' created successfully.")
    cursor.close()
    conn.close()

if __name__ == "__main__":
        create_database()
