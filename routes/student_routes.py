from flask import jsonify, request
from models.student_model import (
    add_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)

def handle_get_students():
    students = get_all_students()
    return jsonify({"students": students}), 200

def handle_get_student(student_id):
    student = get_student_by_id(student_id)
    if student:
        return jsonify({"student": student}), 200
    return jsonify({"error": "Student not found"}), 404

def handle_add_student():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    student_id = add_student(
        data.get("name"),
        data.get("age"),
        data.get("email"),
        data.get("course")
    )
    return jsonify({"message": "Student created", "id": student_id}), 201

def handle_update_student(student_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    update_student(
        student_id,
        data.get("name"),
        data.get("age"),
        data.get("email"),
        data.get("course")
    )
    return jsonify({"message": "Student updated"}), 200

def handle_delete_student(student_id):
    delete_student(student_id)
    return jsonify({"message": "Student deleted"}), 200
