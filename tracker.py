"""
CLI LLM Model Tracker

This is a simple SQLite-based CLI app to store and manage LLM models.

Features:
- Add a model (name, provider)
- List all models
- Simple command loop (add, list, exit)

Keep implementation simple and beginner-friendly.
"""

import sqlite3

# connect to sqlite database
conn = sqlite3.connect("models.db")
cursor = conn.cursor()

# create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS models (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    provider TEXT NOT NULL
)
""")
conn.commit()


# function: add a model to the database
def add_model(name, provider):
    cursor.execute("INSERT INTO models (name, provider) VALUES (?, ?)", (name, provider))
    conn.commit()
    print(f"Model '{name}' by '{provider}' added successfully.")


# function: list all models
def list_models():
    cursor.execute("SELECT id, name, provider FROM models")
    rows = cursor.fetchall()
    if not rows:
        print("No models found.")
        return
    print(f"\n{'ID':<5} {'Name':<30} {'Provider':<20}")
    print("-" * 55)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<30} {row[2]:<20}")


# simple CLI loop
def main():
    while True:
        command = input("\nEnter command (add/list/exit): ").strip().lower()

        if command == "add":
            name = input("Model name: ").strip()
            provider = input("Provider: ").strip()
            add_model(name, provider)

        elif command == "list":
            list_models()

        elif command == "exit":
            conn.close()
            print("Goodbye!")
            break

        else:
            print("Unknown command")


if __name__ == "__main__":
    main()
