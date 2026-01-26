import psycopg2

# connect database
conn = psycopg2.connect(dbname="db_books", host="127.0.0.1", user="postgres", password="qwerty", port="5432")
cursor = conn.cursor()

# create database & table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id SERIAL PRIMARY KEY,
        title TEXT,
        image TEXT,
        author TEXT,
        description TEXT,
        file_path TEXT,
        format TEXT
    )
""")

conn.commit()


# close connect
cursor.close()
conn.close()
