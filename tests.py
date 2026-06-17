import unittest
from backend.auth_utils import hash_password, verify_password
from backend.repository_sql import SQLRepository
from backend.repository_orm import ORMRepository
import os

class TestSchoolJournal(unittest.TestCase):
    
    def test_password_hashing(self):
        """Test password hashing and verification"""
        password = "my_secret_pass"
        h = hash_password(password)
        self.assertTrue(verify_password(h, password))
        self.assertFalse(verify_password(h, "wrong_pass"))
        print("\n[TEST] Password hashing verified successfully.")

    def test_crud_sql(self):
        """Test CRUD operations via Raw SQL"""
        db = "test_sql.db"
        if os.path.exists(db): os.remove(db)
        repo = SQLRepository(db)
        
        # Create
        sid = repo.add_student("Ivan Ivanov", "10A")
        self.assertIsNotNone(sid)
        
        # Read / Filter
        students = repo.get_students("Ivan")
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0]['full_name'], "Ivan Ivanov")
        
        # Update
        repo.update_student(sid, "Ivan Petrov", "10B")
        updated = repo.get_students()[0]
        self.assertEqual(updated['full_name'], "Ivan Petrov")
        
        # Delete
        repo.delete_student(sid)
        self.assertEqual(len(repo.get_students()), 0)
        print("[TEST] Raw SQL CRUD verified successfully.")

    def test_crud_orm(self):
        """Test CRUD operations via ORM"""
        db = "test_orm.db"
        if os.path.exists(db): os.remove(db)
        repo = ORMRepository(db)
        
        # Create
        sid = repo.add_student("Maria Sidorova", "11B")
        self.assertIsNotNone(sid)
        
        # Read
        students = repo.get_students()
        self.assertEqual(len(students), 1)
        
        # Delete
        repo.delete_student(sid)
        self.assertEqual(len(repo.get_students()), 0)
        print("[TEST] ORM CRUD verified successfully.")

if __name__ == '__main__':
    unittest.main()
