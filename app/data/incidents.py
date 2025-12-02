from app.data.db import get_connection
import pandas as pd

def insert_incident(date, incident_type, severity, status, description, reported_by=None):
    """
    Insert a new cyber incident into the database.
    Returns the ID of the inserted record.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO cyber_incidents
        (date, incident_type, severity, status, description, reported_by)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (date, incident_type, severity, status, description, reported_by))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return new_id


def get_all_incidents():
    """
    Return all incidents as a pandas DataFrame.
    """
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM cyber_incidents", conn)
    conn.close()
    return df


def update_incident_status(incident_id, new_status):
    """
    Update the status of a specific incident.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE cyber_incidents
        SET status = ?
        WHERE id = ?
    """, (new_status, incident_id))

    conn.commit()
    updated_rows = cursor.rowcount
    conn.close()

    return updated_rows


def delete_incident(incident_id):
    """
    Delete an incident by ID.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM cyber_incidents WHERE id = ?", (incident_id,))
    conn.commit()

    deleted_rows = cursor.rowcount
    conn.close()

    return deleted_rows