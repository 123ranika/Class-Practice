
import sqlite3

conn = sqlite3.connect("studentinfo.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    age INTEGER
)
""")
conn.commit()


# Add student
def add_student():
    name = input("Enter name: ")
    address = input("Enter address: ")
    age = int(input("Enter age: "))

    cursor.execute(
        "INSERT INTO students (name, address, age) VALUES (?, ?, ?)",
        (name, address, age)
    )
    conn.commit()
    print("Student added!")


# Update student
def update_student():
    id = int(input("Enter student ID: "))
    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    cursor.execute(
        "UPDATE students SET name=?, address=?, age=? WHERE id=?",
        (name, address, age, id)
    )
    conn.commit()
    print("Student updated!")


# Delete student
def delete_student():
    id = int(input("Enter student ID: "))

    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    print("Student deleted!")


# Search student
def search_student():
    id = int(input("Enter student ID: "))

    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    result = cursor.fetchone()

    print(result)


# Menu
try:
    while True:
        print("\n1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            update_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            search_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

finally:
    conn.close()
    print("Database connection closed!")
