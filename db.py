import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="nikhithaa@242",
        database="price_notifier"
    )
    return connection