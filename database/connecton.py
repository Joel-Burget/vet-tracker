import mysql.connector
from database.db_config import load_config


def get_connection():

    db = load_config()

    connection = mysql.connector.connect(
        host=db["host"],
        database=db["database"],
        user=db["user"],
        password=db["password"],
        port=int(db["port"])
    )

    return connection