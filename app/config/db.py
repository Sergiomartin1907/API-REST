import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="sneaker_user", # Cambia por tu usuario
        password="sneaker_pass123", # Cambia por tu password
        database="sneaker_store"
    )