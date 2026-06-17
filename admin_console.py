import sys
from backend.repository_sql import SQLRepository
from backend.repository_orm import ORMRepository

def main():
    print("--- School Journal ADMIN CONSOLE ---")
    mode = input("Select Mode (1: SQL, 2: ORM): ")
    repo = SQLRepository() if mode == '1' else ORMRepository()
    
    while True:
        print("\n1. List Students\n2. Add Student\n3. Delete Student\n4. Exit")
        choice = input("> ")
        
        if choice == '1':
            f = input("Filter name (enter to skip): ")
            ss = repo.get_students(f if f else None)
            for s in ss:
                print(f"ID: {s['id']} | Name: {s['full_name']} | Class: {s['class_name']}")
        elif choice == '2':
            name = input("Name: ")
            cls = input("Class: ")
            repo.add_student(name, cls)
            print("Added.")
        elif choice == '3':
            sid = input("ID to delete: ")
            repo.delete_student(int(sid))
            print("Deleted.")
        elif choice == '4':
            break

if __name__ == "__main__":
    main()
