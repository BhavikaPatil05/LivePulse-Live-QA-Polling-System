from database.db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

print("\nDATABASE TABLES")
print("----------------------")

for table in tables:
    print(table["name"])

print("----------------------")
print("Total tables:", len(tables))

conn.close()
