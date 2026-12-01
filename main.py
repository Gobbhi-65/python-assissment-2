"""Run the complete student and business data-processing project."""

from pathlib import Path

from collections_ops import collection_summary
from data_cleaning import clean_data
from data_loader import dataframe_from_records, load_csv, overview
from numpy_analysis import numpy_statistics
from pandas_analysis import (
    assign_grades,
    filter_students,
    frequency_analysis,
    merge_department_information,
    sales_analysis,
    student_groupings,
)
from reports import data_quality_report, sales_report, student_report, write_outputs


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUT = ROOT / "output"
STUDENT_COLUMNS = ["student_id", "name", "department", "gender", "maths", "science", "english", "attendance_pct", "city"]
SALES_COLUMNS = ["order_id", "product", "category", "region", "quantity", "unit_price", "order_date"]


def main() -> None:
    """Execute load, clean, analyse, report, and export stages."""
    students = load_csv(DATA / "students_dirty.csv", STUDENT_COLUMNS)
    sales = load_csv(DATA / "sales_dirty.csv", SALES_COLUMNS)
    departments = load_csv(DATA / "departments.csv", ["department", "hod", "building"])
    if students is None or sales is None or departments is None:
        return
    student_records = students.to_dict("records")
    records_frame = dataframe_from_records(student_records)
    print(overview(records_frame, "Student data loaded from list of dictionaries"))
    print(overview(sales, "Sales data loaded from CSV"))
    clean_students, student_quality = clean_data(
        students, "student_id", ["maths", "science", "english", "attendance_pct"], ["name", "department", "gender", "city"],
        numeric_strategy="mean", text_strategy="Unknown", marks_columns=["maths", "science", "english"],
    )
    clean_sales, sales_quality = clean_data(
        sales, "order_id", ["quantity", "unit_price"], ["product", "category", "region", "order_date"],
        numeric_strategy="mean", text_strategy="Unknown", quantity_column="quantity",
    )
    students_with_stats, numpy_stats = numpy_statistics(clean_students, ["maths", "science", "english"])
    students_analysed = assign_grades(students_with_stats)
    student_groups = student_groupings(students_analysed)
    frequencies = frequency_analysis(students_analysed)
    student_filters = filter_students(students_analysed)
    collection_results = collection_summary(students_analysed.to_dict("records"))
    merged_students = merge_department_information(students_analysed, departments)
    sales_results = sales_analysis(clean_sales)
    reports = {
        "student_performance_report": student_report(students_analysed, student_groups, frequencies),
        "business_sales_report": sales_report(sales_results),
        "data_quality_report": data_quality_report(student_quality, sales_quality),
        "analysis_summary": "\n\n".join([
            "COLLECTIONS\n" + str(collection_results),
            "NUMPY STATISTICS\n" + str(numpy_stats),
            "FILTER: maths > 80\n" + student_filters["maths_above_80"].to_string(index=False),
            "FILTER: CSE and attendance >= 75\n" + student_filters["cse_attendance_75_or_more"].to_string(index=False),
        ]),
    }
    tables = {
        "students_cleaned": students_analysed,
        "sales_cleaned": sales_results["data"],
        "department_summary": student_groups["department"],
        "grade_distribution": frequencies["grade_distribution"],
        "department_gender_crosstab": frequencies["department_gender_crosstab"],
        "sales_by_region": sales_results["region"],
        "sales_by_category": sales_results["category"],
        "monthly_sales": sales_results["monthly"],
        "revenue_pivot": sales_results["pivot"],
        "students_with_departments": merged_students,
    }
    write_outputs(OUTPUT, reports, tables)
    print("\n".join(reports.values()))
    print(f"\nReports and tables saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
