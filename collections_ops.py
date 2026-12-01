"""Collection-based analysis for student records."""

from collections import Counter


SUBJECTS = ("maths", "science", "english")
GRADE_BOUNDARIES = (35, 50, 60, 70, 80, 90)


def count_frequency(items: list[str]) -> dict[str, int]:
    """Count item occurrences with a dictionary."""
    return dict(Counter(items))


def unique_values(records: list[dict], key: str) -> set:
    """Return the unique values for a key across record dictionaries."""
    return {record[key] for record in records}


def collection_summary(records: list[dict]) -> dict:
    """Use lists, tuples, sets, and dictionaries for required student analysis."""
    departments = unique_values(records, "department")
    cities = unique_values(records, "city")
    cse_students = {record["student_id"] for record in records if record["department"] == "Cse"}
    attendance_above_75 = {record["student_id"] for record in records if record["attendance_pct"] > 75}
    sorted_records = sorted(records, key=lambda record: record["total"], reverse=True)
    return {
        "subjects": SUBJECTS,
        "grade_boundaries": GRADE_BOUNDARIES,
        "unique_departments": departments,
        "unique_cities": cities,
        "department_counts": count_frequency([record["department"] for record in records]),
        "cse_and_attendance_above_75": cse_students & attendance_above_75,
        "cse_or_attendance_above_75": cse_students | attendance_above_75,
        "cse_only_or_attendance_only": cse_students ^ attendance_above_75,
        "top_student_by_total": sorted_records[0]["name"] if sorted_records else None,
    }
