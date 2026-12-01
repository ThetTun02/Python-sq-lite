import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

#CREATE TABLE
cursor.execute("""
    CREATE TABLE games (
        id INTEGER,
        title TEXT,
        hours_played INTEGER
    )
""")

#INSERT INTO
cursor.execute("INSERT INTO games VALUES (1, 'Dota 2', 3000)")
cursor.execute("INSERT INTO games VALUES (2, 'Elden Ring', 80)")
cursor.execute("INSERT INTO games VALUES (3, 'Doom Eternal', 25)")
cursor.execute("INSERT INTO games VALUES (4, 'GTA V', 500)")
connection.commit()

#SELECT with WHERE
cursor.execute("SELECT * FROM games WHERE hours_played > 50")
rows = cursor.fetchall()
for row in rows:
    print(row)

connection.close()