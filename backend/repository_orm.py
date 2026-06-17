from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.models import Base, Student, Grade, User, Subject
from backend.auth_utils import hash_password

class ORMRepository:
    def __init__(self, db_path="school_orm.db"):
        self.engine = create_engine(f"sqlite:///{db_path}")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self._init_admin()

    def _init_admin(self):
        session = self.Session()
        # Create default admin
        if not session.query(User).filter_by(username='admin').first():
            admin = User(username='admin', password_hash=hash_password('admin'), role='admin')
            session.add(admin)
        
        # Create default teacher
        if not session.query(User).filter_by(username='teacher').first():
            teacher = User(username='teacher', password_hash=hash_password('teacher'), role='teacher')
            session.add(teacher)
            
        # Default subjects
        for sub_name in ["Математика", "Физика", "Информатика", "История"]:
            if not session.query(Subject).filter_by(name=sub_name).first():
                session.add(Subject(name=sub_name))
            
        session.commit()
        session.close()

    def add_student(self, name, class_name):
        session = self.Session()
        new_s = Student(full_name=name, class_name=class_name)
        session.add(new_s)
        session.commit()
        sid = new_s.id
        session.close()
        return sid

    def get_subjects(self):
        session = self.Session()
        res = session.query(Subject).all()
        data = [{"id": s.id, "name": s.name} for s in res]
        session.close()
        return data

    def add_grade(self, student_id, subject_id, value):
        session = self.Session()
        grade = Grade(student_id=student_id, subject_id=subject_id, value=value)
        session.add(grade)
        session.commit()
        session.close()

    def get_grades_full(self):
        session = self.Session()
        res = session.query(Grade).all()
        data = [{"id": g.id, "student": g.student.full_name, "subject": g.subject.name, "value": g.value} for g in res]
        session.close()
        return data

    def get_students(self, filter_name=None):
        session = self.Session()
        query = session.query(Student)
        if filter_name:
            query = query.filter(Student.full_name.ilike(f"%{filter_name}%"))
        res = query.all()
        data = [{"id": s.id, "full_name": s.full_name, "class_name": s.class_name} for s in res]
        session.close()
        return data

    def update_student(self, sid, name, class_name):
        session = self.Session()
        s = session.query(Student).get(sid)
        if s:
            s.full_name = name
            s.class_name = class_name
            session.commit()
        session.close()

    def delete_student(self, sid):
        session = self.Session()
        s = session.query(Student).get(sid)
        if s:
            session.delete(s)
            session.commit()
        session.close()

    def get_user(self, username):
        session = self.Session()
        u = session.query(User).filter_by(username=username).first()
        if u:
            return {"id": u.id, "username": u.username, "password_hash": u.password_hash, "role": u.role}
        return None
