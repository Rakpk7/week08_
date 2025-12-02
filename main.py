from app.data.schema import create_all_tables, load_all_csv_data
from app.services.user_service import migrate_users_from_file, register_user, login_user
from app.data.incidents import insert_incident, get_all_incidents
from app.data.datasets import get_all_datasets
from app.data.tickets import get_all_tickets


def main():
    print("\n-------------------------------")
    print("     WEEK 8 – DATABASE DEMO    ")
    print("-------------------------------")

    # 1. Create the database tables
    print("\n[1] Setting up tables...")
    create_all_tables()

    # 2. Migration from Week 7 users.txt
    print("[2] Moving users from users.txt into the database...")
    migrate_users_from_file()

    # 3. Load CSV data into tables
    print("[3] Importing CSV files...")
    load_all_csv_data()

    # 4. Creating a few sample users (Ali, Ahmad, Abdullah)
    print("\n[4] Adding some sample users...")

    sample_users = [
        ("ali", "AliPass123!", "analyst"),
        ("ahmad", "AhmadSec11!", "user"),
        ("abdullah", "Abdullah22!", "manager")
    ]

    for username, password, role in sample_users:
        ok, msg = register_user(username, password, role)
        print(msg)

    # Try logging in Ali
    print("\n[5] Testing a login with Ali...")
    ok, msg = login_user("ali", "AliPass123!")
    print(msg)

    # 6. Insert one test incident for Abdullah
    print("\n[6] Adding a test cyber incident for Abdullah...")
    test_id = insert_incident(
        "2024-02-20",
        "Unauthorized Access",
        "High",
        "Open",
        "Someone attempted to open restricted files",
        "abdullah"
    )
    print(f"Sample incident created with ID: {test_id}")

    # 7. Displaying tables
    print("\n[7] Cyber Incidents Table:")
    print(get_all_incidents())

    print("\n[8] Dataset Metadata Table:")
    print(get_all_datasets())

    print("\n[9] IT Tickets Table:")
    print(get_all_tickets())

    print("\n-------------------------------")
    print("   WEEK 8 SETUP COMPLETE ✔️")
    print("-------------------------------")


if __name__ == "__main__":
    main()