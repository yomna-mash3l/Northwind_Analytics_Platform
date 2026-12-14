
import pandas as pd
from src.database.connection import get_db_connection


def load_table(table_name):
    connection = get_db_connection()

    try:
        query = f'SELECT * FROM "{table_name}"'
        df = pd.read_sql_query(query, connection)
        return df

    finally:
        connection.close()
