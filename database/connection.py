import os
import mysql.connector
from dotenv import load_dotenv

#load variables from mysql
load_dotenv()

def get_connection():
    """ return a connectionto the mysql database """
    connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        port=int(os.getenv("MYSQL_PORT",3306)),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
    return connection

if __name__ == "__main__":
  try:
      conn = get_connection()
      if conn.is_connected():
          print("Connected to the database")
      conn.close()
      print("Connection closed")
  except Exception as e:
      print(f"Error occurred: {e}")