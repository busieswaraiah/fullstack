import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="BUSI@25147ESWAR#5507",
        database="employee_portal"
    )
