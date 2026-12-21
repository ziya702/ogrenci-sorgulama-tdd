from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada():
    result = find_student(STUDENTS, "20260001")
    assert result["student_no"] == "20260001"
    assert result["name"] == "Ada Deniz"


def test_s3_finds_ege():
    assert find_student(STUDENTS, "20260002")["name"] == "Ege Kaya"


def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_partial_number_does_not_match():
    assert find_student(STUDENTS, "2026") is None


def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None


def test_s8_source_unchanged_and_repeatable():
    before = [dict(student) for student in STUDENTS]
    first = find_student(STUDENTS, "20260002")
    second = find_student(STUDENTS, "20260002")
    assert first == second
    assert STUDENTS == before


def test_extra_ignores_surrounding_spaces():
    assert find_student(STUDENTS, " 20260001 ")["name"] == "Ada Deniz"
