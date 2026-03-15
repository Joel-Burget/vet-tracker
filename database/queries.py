from database.connecton import get_connection


def run_query(query, params=None):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(query, params or ())

    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return results


def run_update(query, params=None):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query, params or ())
    conn.commit()

    cursor.close()
    conn.close()