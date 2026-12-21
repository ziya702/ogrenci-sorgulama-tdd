def find_student(students, student_no):
    for student in students:
        if student["student_no"] == student_no:
            return student
    return None
