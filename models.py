from database import get_db_connection

def insert_url(original_url, short_code):
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO urls (original_url, short_code) VALUES (?, ?)',
        (original_url, short_code)
    )
    conn.commit()
    conn.close()

def get_url(short_code):
    conn = get_db_connection()
    url = conn.execute(
        'SELECT original_url FROM urls WHERE short_code = ?',
        (short_code,)
    ).fetchone()
    conn.close()
    return url