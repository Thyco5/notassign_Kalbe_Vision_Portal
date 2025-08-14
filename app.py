import os
import pyodbc
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- NEW: Pointing to the ProcessData database from your .env file ---
server = os.getenv('PROC_DB_SERVER')
database = os.getenv('PROC_DB_NAME')
username = os.getenv('PROC_DB_USER')
password = os.getenv('PROC_DB_PASSWORD')
output_file = 'processdata_schema.txt' # A new output file name

# Check for missing config
if not all([server, database, username, password]):
    print("❌ ERROR: Ensure PROC_DB variables are set in your .env file.")
    exit()

# Connection string
conn_str = (
    f'DRIVER={{ODBC Driver 17 for SQL Server}};'
    f'SERVER={server};'
    f'DATABASE={database};'
    f'UID={username};'
    f'PWD={password};'
    f'TrustServerCertificate=yes;'
)

try:
    print(f"--> Connecting to Central ProcessData DB at {server}...")
    cnxn = pyodbc.connect(conn_str)
    cursor = cnxn.cursor()
    print("    ✅ Success! Connected.")

    # --- Let's look at the first 10 rows of the vLogData view ---
    print("\n--> Peeking inside the 'vLogData' view...")
    # The [TOP 10] makes it fast
    query = "SELECT TOP 10 * FROM [ProcessData].[dbo].[vLogData]"
    
    cursor.execute(query)
    
    # Get column names from the cursor description
    columns = [column[0] for column in cursor.description]
    print("    Columns:", columns)

    print("\n--- Sample Data ---")
    for row in cursor.fetchall():
        print(row)

    print("\n\n--- Let's find what 'Groups' exist (e.g., WTP, Compressed Air) ---")
    group_query = "SELECT DISTINCT GroupL1, GroupL2 FROM [ProcessData].[dbo].[vLogData]"
    
    cursor.execute(group_query)
    print("    Found the following groups:")
    for group in cursor.fetchall():
        print(f"    - Group L1: {group[0]}, Group L2: {group[1]}")

    print("\n✅ Discovery complete. This gives us a great overview of the ProcessData source.")

    cursor.close()
    cnxn.close()

except Exception as e:
    print(f"\n❌ ERROR: {e}")