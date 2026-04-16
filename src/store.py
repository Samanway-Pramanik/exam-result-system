import sqlite3

def store_data(df):
    conn = sqlite3.connect("database/results.db")

    df.to_sql("results", conn, if_exists="replace", index=False)

    conn.close()