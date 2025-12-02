from app.data.db import get_connection
import pandas as pd

def insert_ticket(ticket_id, priority, status, category, subject, description,
                  created_date, resolved_date=None, assigned_to=None):
    """
    Insert a new IT ticket.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO it_tickets
        (ticket_id, priority, status, category, subject, description,
         created_date, resolved_date, assigned_to)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (ticket_id, priority, status, category, subject, description,
          created_date, resolved_date, assigned_to))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return new_id


def get_all_tickets():
    """
    Return all IT tickets as a pandas DataFrame.
    """
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM it_tickets", conn)
    conn.close()
    return df


def update_ticket_status(ticket_row_id, new_status):
    """
    Update the status of a ticket using its database row ID.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE it_tickets
        SET status = ?
        WHERE id = ?
    """, (new_status, ticket_row_id))

    conn.commit()
    rows = cursor.rowcount
    conn.close()

    return rows


def delete_ticket(ticket_row_id):
    """
    Delete a ticket by row ID.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM it_tickets WHERE id = ?", (ticket_row_id,))
    conn.commit()

    rows = cursor.rowcount
    conn.close()

    return rows