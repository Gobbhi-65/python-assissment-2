"""Plain-text reports and CSV exports."""

from datetime import date
from pathlib import Path

import pandas as pd


def _table(dataframe: pd.DataFrame) -> str:
    """Format a DataFrame with rounded numerical values."""
    return dataframe.round(2).to_string()


def data_quality_report(student_summary: dict, sales_summary: dict) -> str:
    """Build the data-quality report text."""
    return "\n".join([
        "DATA QUALITY REPORT", "=" * 70, f"Date: {date.today().isoformat()}", "",
        "STUDENT DATA", str(student_summary), "", "SALES DATA", str(sales_summary), "=" * 70,
    ])


def student_report(dataframe: pd.DataFrame, groupings: dict, frequencies: dict) -> str:
    """Build the student performance report text."""
    if dataframe.empty:
        return "No data available"
    top = dataframe.nlargest(5, "percentage")[["name", "department", "percentage", "grade"]]
    bottom = dataframe.nsmallest(5, "percentage")[["name", "department", "percentage", "grade"]]
    concerns = dataframe[dataframe["attendance_pct"] < 75][["name", "attendance_pct", "city"]]
    best_department = groupings["department"]["avg_total"].idxmax()
    best_average = groupings["department"].loc[best_department, "avg_total"] / 3
    return "\n".join([
        "STUDENT PERFORMANCE REPORT", "=" * 70, f"Date: {date.today().isoformat()}",
        f"Total students analysed: {len(dataframe)}", f"Overall average: {dataframe['percentage'].mean():.2f}%",
        f"Pass / Fail: {(dataframe['result'] == 'Pass').sum()} / {(dataframe['result'] == 'Fail').sum()}", "",
        "DEPARTMENT SUMMARY", _table(groupings["department"]), "", "TOP 5 STUDENTS", _table(top), "", "BOTTOM 5 STUDENTS", _table(bottom),
        "", "GRADE DISTRIBUTION", _table(frequencies["grade_distribution"]), "", "ATTENDANCE CONCERNS (<75%)", _table(concerns) if not concerns.empty else "None",
        "", "INSIGHTS", f"* {best_department} has the highest average percentage ({best_average:.2f}%).",
        f"* {(dataframe['result'] == 'Fail').mean() * 100:.2f}% of students failed at least one subject.", "=" * 70,
    ])


def sales_report(analysis: dict) -> str:
    """Build the business sales report text."""
    dataframe = analysis["data"]
    if dataframe.empty:
        return "No data available"
    products = analysis["product"]
    best_product = products["total_revenue"].idxmax()
    worst_product = products["total_revenue"].idxmin()
    best_month = analysis["monthly"]["total_revenue"].idxmax()
    return "\n".join([
        "BUSINESS SALES REPORT", "=" * 70, f"Date: {date.today().isoformat()}", f"Total orders: {len(dataframe)}",
        f"Total revenue: {dataframe['revenue'].sum():,.2f}", f"Average order value: {dataframe['revenue'].mean():,.2f}", "",
        "REVENUE BY REGION", _table(analysis["region"]), "", "REVENUE BY CATEGORY", _table(analysis["category"]), "",
        "REVENUE PIVOT: REGION X CATEGORY", _table(analysis["pivot"]), "",
        f"Best product: {best_product} ({products.loc[best_product, 'total_revenue']:,.2f})",
        f"Worst product: {worst_product} ({products.loc[worst_product, 'total_revenue']:,.2f})", f"Best month: {best_month}", "=" * 70,
    ])


def write_outputs(output_path: str | Path, reports: dict[str, str], tables: dict[str, pd.DataFrame]) -> None:
    """Write all textual reports and analytical tables."""
    target = Path(output_path)
    target.mkdir(parents=True, exist_ok=True)
    for name, content in reports.items():
        (target / f"{name}.txt").write_text(content, encoding="utf-8")
    for name, table in tables.items():
        table.to_csv(target / f"{name}.csv")
