# Week 8 – Database Layer LAB (CST1510)
### Multi-Domain Intelligence Platform  
**Name:** Raahemeen Ahmad Khan  
**Student ID:** M01051518  

This week’s task was mainly focused on moving from simple text-file based storage (like users.txt) to a proper SQLite database.  
I built a full backend structure that can handle users, cyber incidents, datasets and IT tickets in a clean and organized way. Everything is split into separate Python files to make the project easier to manage and more realistic.

---

## What I Completed in Week 8

### 1. SQLite Database Setup
- Created `intelligence_platform.db` inside the DATA folder.
- The database is generated automatically when the project runs.

### 2. Table Creation (Schema)
Inside `app/data/schema.py`, I added code to create all the required tables:
- `users`
- `cyber_incidents`
- `datasets_metadata`
- `it_tickets`

This makes the whole structure more professional and expandable.

### 3. User Authentication (bcrypt)
In `app/services/user_service.py`, I implemented:
- Password hashing using bcrypt  
- Login verification  
- Registering new users  
- Migration of old Week 7 users from `users.txt`  

This makes the authentication secure and upgradable.

### 4. CRUD Functions
I created Create/Read/Update/Delete functions for:
- Users  
- Cyber incidents  
- Datasets  
- IT tickets  

These are inside:
- `users.py`
- `incidents.py`
- `datasets.py`
- `tickets.py`

They allow the platform to insert new data and update or remove existing data.

### 5. CSV Loading
All CSV files placed inside the DATA folder:
- `cyber_incidents.csv`
- `datasets_metadata.csv`
- `it_tickets.csv`

can be loaded into the database and viewed as DataFrames using pandas.

### 6. Main Runner File
I created a `main.py` file which:
- Creates all database tables  
- Migrates users from Week 7  
- Registers a sample user  
- Tests login  
- Inserts a sample cyber incident  
- Displays datasets and tickets  

This acts as a quick way to verify everything is working correctly.

---

## Folder Structure