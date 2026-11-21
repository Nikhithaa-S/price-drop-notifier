import mysql.connector


def connect_db():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="price_notifier"
    )

    return connection