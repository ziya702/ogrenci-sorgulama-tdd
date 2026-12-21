from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada():
    result = find_student(STUDENTS, "20260001")
    assert result["student_no"] == "20260001"
    assert result["name"] == "Ada Deniz"


def test_s3_finds_ege():
    assert find_student(STUDENTS, "20260002")["name"] == "Ege Kaya"
