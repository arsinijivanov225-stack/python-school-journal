from flask import Flask, request, jsonify
from backend.repository_sql import SQLRepository
from backend.repository_orm import ORMRepository
from backend.auth_utils import verify_password
import os

app = Flask(__name__)

try:
    import flask_sqlalchemy
    print("[OK] flask-sqlalchemy is installed")
except ImportError:
    print("[WARNING] flask-sqlalchemy not found, installing now...")
    import os
    os.system("pip install flask-sqlalchemy")

# Repository Factory / Strategy Pattern
# Can be changed via env var or config
REPO_TYPE = os.getenv("REPO_TYPE", "ORM") 

if REPO_TYPE == "SQL":
    repo = SQLRepository()
    print("Using RAW SQL Repository")
else:
    repo = ORMRepository()
    print("Using ORM Repository")

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = repo.get_user(data.get('username'))
    if user and verify_password(user['password_hash'], data.get('password')):
        return jsonify({"status": "ok", "role": user['role']})
    return jsonify({"status": "error", "message": "Invalid credentials"}), 401

@app.route('/students', methods=['GET'])
def get_students():
    name_filter = request.args.get('filter')
    return jsonify(repo.get_students(name_filter))

@app.route('/subjects', methods=['GET'])
def get_subjects():
    return jsonify(repo.get_subjects())

@app.route('/grades', methods=['GET'])
def get_grades():
    return jsonify(repo.get_grades_full())

@app.route('/grades', methods=['POST'])
def add_grade():
    data = request.json
    repo.add_grade(data['student_id'], data['subject_id'], data['value'])
    return jsonify({"status": "created"})

@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    sid = repo.add_student(data['full_name'], data['class_name'])
    return jsonify({"id": sid, "status": "created"})

@app.route('/students/<int:sid>', methods=['PUT'])
def update_student(sid):
    data = request.json
    repo.update_student(sid, data['full_name'], data['class_name'])
    return jsonify({"status": "updated"})

@app.route('/students/<int:sid>', methods=['DELETE'])
def delete_student(sid):
    repo.delete_student(sid)
    return jsonify({"status": "deleted"})

if __name__ == '__main__':
    print("--- Starting School Journal Server on port 5050 ---")
    app.run(port=5050)
