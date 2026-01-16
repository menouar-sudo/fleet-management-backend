import mysql.connector
from tabulate import tabulate


class DatabaseManager:

    def __init__(self):
        self.conn = None
        self.cursor = None

    def open_connection(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="password",
            auth_plugin="mysql_native_password"
        )
        # Use self.conn, not conn
        self.cursor = self.conn.cursor(dictionary=True)
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS practice_db")
        self.cursor.execute("USE practice_db")

    def execute_query(self, query, params=None):
        self.cursor.execute(query, params or ())
        self.conn.commit() 

    def fetch_all(self, query, params=None):
     
        self.cursor.execute(query, params or ())
        return self.cursor.fetchall()
    

    def display_table(self, table_name):# used to display any table, must be string
        self.cursor.execute(f"""SELECT * FROM {table_name}
                                WHERE status = 'active' """)
        rows = self.cursor.fetchall()
        colalign = ["center"] * len(rows[0])
        if rows:
            headers = "keys"
            colalign = ["center"] * len(rows[0])
            print(tabulate(
                rows,
                headers=headers,
                tablefmt="grid",
                colalign=colalign
            ))
        else:
            print("No data found.")


    def close_connection(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()


    




