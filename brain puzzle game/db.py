import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="brain_puzzle"
    )

def get_player(username):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM players WHERE username = %s", (username,))
    data = cursor.fetchone()
    cursor.close(); conn.close()
    return data

def create_player(username):
    if not get_player(username):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO players (username) VALUES (%s)", (username,))
        conn.commit()
        cursor.close(); conn.close()

def update_progress(username, score, level):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE players SET score = %s, level = %s WHERE username = %s",
        (score, level, username)
    )
    conn.commit()
    cursor.close(); conn.close()
