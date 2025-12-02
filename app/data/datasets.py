from app.data.db import get_connection
import pandas as pd

def insert_dataset(name, category, source, last_updated, record_count, file_size_mb):
    """
    Insert a new dataset record.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO datasets_metadata
        (dataset_name, category, source, last_updated, record_count, file_size_mb)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, category, source, last_updated, record_count, file_size_mb))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return new_id


def get_all_datasets():
    """
    Return all datasets as DataFrame.
    """
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM datasets_metadata", conn)
    conn.close()
    return df


def update_dataset_last_updated(dataset_id, new_date):
    """
    Update only the last_updated field.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE datasets_metadata
        SET last_updated = ?
        WHERE id = ?
    """, (new_date, dataset_id))

    conn.commit()
    rows = cursor.rowcount
    conn.close()

    return rows


def delete_dataset(dataset_id):
    """
    Remove a dataset entry.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM datasets_metadata WHERE id = ?", (dataset_id,))
    conn.commit()

    rows = cursor.rowcount
    conn.close()

    return rows