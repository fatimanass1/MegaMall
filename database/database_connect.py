import sqlite3


# set a connection for database with sqlite3
def get_db_connection():
    conn = sqlite3.connect('database/database.db')
    conn.row_factory = sqlite3.Row
    return conn

# close database connection
def close_db_connection(conn):
    if conn is not None:
        conn.close()

def select_query(query, params=()):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        result = cursor.execute(query, params).fetchall()
        return result
    except Exception as e:
        print(f"Database query error: {e}")
        return None
    finally:
        close_db_connection(conn)

def execute_query(query, params=()):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Database execute error: {e}")
    finally:
        close_db_connection(conn)

def get_user_by_id(user_id):
    conn = get_db_connection()
    user = conn.execute(
        'SELECT * FROM users WHERE user_id = ?', (user_id,)
    ).fetchone()
    conn.close()
    return user