import sqlite3

conn = sqlite3.connect("guild.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS members(
    name TEXT,
    points INTEGER
)""")

def add_member(name):
    cur.execute("INSERT INTO members VALUES (?,?)", (name, 0))
    conn.commit()

def add_points(name):
    cur.execute("UPDATE members SET points = points + 10 WHERE name=?", (name,))
    conn.commit()

def get_leaderboard():
    cur.execute("SELECT * FROM members ORDER BY points DESC")
    return cur.fetchall()