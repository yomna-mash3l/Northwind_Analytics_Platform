
from connection import get_db_connection

try:
    connection = get_db_connection()

    print("Database connection established successfully!")

    print("Database:", connection.info.dbname)
    print("Host:", connection.info.host)
    print("Port:", connection.info.port)

    connection.close()
    print("Connection closed successfully.")

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)
