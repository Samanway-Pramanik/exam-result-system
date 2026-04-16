import sqlite3
import pandas as pd

def get_result(roll):

    conn = sqlite3.connect("database/results.db")

    query = f"SELECT * FROM results WHERE roll_no = {roll}"
    result = pd.read_sql(query, conn)
    
    conn.close()
    return result