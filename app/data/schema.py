from app.data.db import get_connection
import pandas as pd

# ==============================
# TABLE CREATION FUNCTIONS
# ==============================

def create_users_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()


def create_cyber_incidents_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cyber_incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            incident_type TEXT,
            severity TEXT,
            status TEXT,
            description TEXT,
            reported_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (reported_by) REFERENCES users(username)
        );
    """)
    conn.commit()


def create_datasets_metadata_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS datasets_metadata (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dataset_name TEXT NOT NULL,
            category TEXT,
            source TEXT,
            last_updated TEXT,
            record_count INTEGER,
            file_size_mb REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()


def create_it_tickets_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS it_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE NOT NULL,
            priority TEXT,
            status TEXT,
            category TEXT,
            subject TEXT,
            description TEXT,
            created_date TEXT,
            resolved_date TEXT,
            assigned_to TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()


def create_all_tables():
    """Create all required tables inside the database."""
    conn = get_connection()
    create_users_table(conn)
    create_cyber_incidents_table(conn)
    create_datasets_metadata_table(conn)
    create_it_tickets_table(conn)
    conn.close()
    print("✔ All tables created successfully!")


# ==============================
# CSV LOADING FUNCTIONS
# ==============================

def load_csv_to_table(csv_path, table_name):
    """Load data from a CSV file into the database table."""
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"❌ Could not read {csv_path}: {e}")
        return 0

    conn = get_connection()

    # REPLACE instead of APPEND (to avoid duplicates)
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    conn.close()
    print(f"✔ Loaded {len(df)} rows into {table_name}")
    return len(df)


def load_all_csv_data():
    """Load ALL CSVs into the database."""
    print("\n📥 Loading all CSV files into the database...")

    total = 0
    total += load_csv_to_table("DATA/cyber_incidents.csv", "cyber_incidents")
    total += load_csv_to_table("DATA/datasets_metadata.csv", "datasets_metadata")
    total += load_csv_to_table("DATA/it_tickets.csv", "it_tickets")

    print(f"\n✔ Finished loading CSV files. Total inserted: {total}")
    return total