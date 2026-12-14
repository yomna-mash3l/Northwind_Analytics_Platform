# هيكون مسؤول عن استكشاف الديتا بيز واستخراج معلومات الـ Tables والـ Columns.
#فهم الـ Schema والعلاقات بين الجداول.

from src.database.connection import get_db_connection
import pandas as pd

def get_tables():

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """

    cursor.execute(query)

    tables = cursor.fetchall()

    cursor.close()
    connection.close()

    return tables



def get_columns_info():

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            table_name,
            column_name,
            data_type,
            is_nullable,
            character_maximum_length,
            ordinal_position
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """

    cursor.execute(query)

    columns = cursor.fetchall()

    column_names = [description[0] for description in cursor.description]

    df_schema = pd.DataFrame(columns, columns=column_names)

    cursor.close()
    connection.close()

    return df_schema


def get_constraints_info():

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            tc.table_name,
            tc.constraint_name,
            tc.constraint_type,
            kcu.column_name,
            ccu.table_name AS foreign_table_name,
            ccu.column_name AS foreign_column_name

        FROM information_schema.table_constraints AS tc

        JOIN information_schema.key_column_usage AS kcu
            ON tc.constraint_name = kcu.constraint_name
            AND tc.table_schema = kcu.table_schema
            AND tc.table_name = kcu.table_name

        LEFT JOIN information_schema.constraint_column_usage AS ccu
            ON tc.constraint_name = ccu.constraint_name
            AND tc.table_schema = ccu.constraint_schema
            AND tc.constraint_type = 'FOREIGN KEY'

        WHERE tc.table_schema = 'public'
        AND tc.constraint_type IN ('PRIMARY KEY', 'FOREIGN KEY')

        ORDER BY tc.table_name, tc.constraint_type;
    """

    cursor.execute(query)

    constraints = cursor.fetchall()

    column_names = [description[0] for description in cursor.description]

    df_constraints = pd.DataFrame(
        constraints,
        columns=column_names
    )

    cursor.close()
    connection.close()

    return df_constraints



if __name__ == "__main__":

    tables = get_tables()

    print("Tables in Northwind Database:\n")

    for table in tables:
        print(table[0])

    print("\nTotal Tables:", len(tables))
    print("\n" + "-" * 50 + "\n")

    #-----------------------------------------------

    df_schema = get_columns_info()

    print(df_schema.to_string(index=False))

    print("\nSchema Shape:", df_schema.shape)
    print("\nNumber of Tables:", df_schema["table_name"].nunique())

    #-----------------------------------------------
    df_constraints = get_constraints_info()

    print("\nPrimary Keys and Foreign Keys:\n")
    print(df_constraints.to_string(index=False))
