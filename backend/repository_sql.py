import sqlite3
from backend.auth_utils import hash_password

class SQLRepository:
    def __init__(self, db_path="school.db"):
        self.db_path = db_path
        self._init_db()

    def _get_conn(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._get_conn() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password_hash TEXT,
                role TEXT
            )""")
            conn.execute("""CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT,
                class_name TEXT
            )""")
            conn.execute("""CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE
            )""")
            conn.execute("""CREATE TABLE IF NOT EXISTS grades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                subject_id INTEGER,
                value INTEGER,
                FOREIGN KEY(student_id) REFERENCES students(id),
                FOREIGN KEY(subject_id) REFERENCES subjects(id)
            )""")
            # Default subjects
            for sub in ["Математика", "Физика", "Информатика", "История"]:
                conn.execute("INSERT OR IGNORE INTO subjects (name) VALUES (?)", (sub,))
            # Create default admin if not exists
            res = conn.execute("SELECT * FROM users WHERE username='admin'").fetchone()
            if not res:
                hp = hash_password("admin")
                conn.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", 
                             ('admin', hp, 'admin'))
            
            res_t = conn.execute("SELECT * FROM users WHERE username='teacher'").fetchone()
            if not res_t:
                hp_t = hash_password("teacher")
                conn.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", 
                             ('teacher', hp_t, 'teacher'))
            conn.commit()

    # CRUD for Students
    def add_student(self, name, class_name):
        with self._get_conn() as conn:
            cur = conn.execute("INSERT INTO students (full_name, class_name) VALUES (?, ?)", (name, class_name))
            return cur.lastrowid

    def get_subjects(self):
        with self._get_conn() as conn:
            res = conn.execute("SELECT * FROM subjects").fetchall()
            return [{"id": r[0], "name": r[1]} for r in res]

    def add_grade(self, student_id, subject_id, value):
        with self._get_conn() as conn:
            conn.execute("INSERT INTO grades (student_id, subject_id, value) VALUES (?, ?, ?)", 
                         (student_id, subject_id, value))
            conn.commit()

    def get_grades_full(self):
        query = """
            SELECT g.id, s.full_name, sub.name, g.value 
            FROM grades g
            JOIN students s ON g.student_id = s.id
            JOIN subjects sub ON g.subject_id = sub.id
        """
        with self._get_conn() as conn:
            res = conn.execute(query).fetchall()
            return [{"id": r[0], "student": r[1], "subject": r[2], "value": r[3]} for r in res]

    def get_students(self, filter_name=None):
        query = "SELECT * FROM students"
        params = []
        if filter_name:
            query += " WHERE full_name LIKE ?"
            params.append(f"%{filter_name}%")
        with self._get_conn() as conn:
            res = conn.execute(query, params).fetchall()
            return [{"id": r[0], "full_name": r[1], "class_name": r[2]} for r in res]

    def update_student(self, sid, name, class_name):
        with self._get_conn() as conn:
            conn.execute("UPDATE students SET full_name=?, class_name=? WHERE id=?", (name, class_name, sid))
            conn.commit()

    def delete_student(self, sid):
        with self._get_conn() as conn:
            conn.execute("DELETE FROM grades WHERE student_id=?", (sid,))
            conn.execute("DELETE FROM students WHERE id=?", (sid,))
            conn.commit()

    def get_user(self, username):
        with self._get_conn() as conn:
            res = conn.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
            if res:
                return {"id": res[0], "username": res[1], "password_hash": res[2], "role": res[3]}
            return None
