from database.db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT * FROM sessions")

events = cursor.fetchall()

print("\nCREATED EVENTS")
print("--------------------------")

for event in events:
    print("ID:", event["id"])
    print("Event:", event["event_name"])
    print("Host:", event["host_name"])
    print("Code:", event["session_code"])
    print("--------------------------")

conn.close()
