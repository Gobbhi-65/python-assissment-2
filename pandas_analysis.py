"""Pandas filtering, sorting, aggregation, and categorical analysis."""

import pandas as pd


def assign_grades(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Add percentage and grade columns from student totals."""
    output = dataframe.copy()
    output["percentage"] = (output["total"] / 300 * 100).round(2)
    output["grade"] = pd.cut(
        output["percentage"],
        bins=[-0.01, 34.999999, 50, 60, 70, 80, 89.999999, 100],
        labels=["F", "E", "D", "C", "B", "A", "A+"],
    )
    return output


def filter_students(dataframe: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return the required single, compound, and membership filters."""
    return {
        "maths_above_80": dataframe[dataframe["maths"] > 80],
        "cse_attendance_75_or_more": dataframe[
            (dataframe["department"] == "Cse") & (dataframe["attendance_pct"] >= 75)
        ],
        "cse_or_ece": dataframe[dataframe["department"].isin(["Cse", "Ece"])],
    }


def student_groupings(dataframe: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Create department, gender, city, and combined student summaries."""
    return {
        "department": dataframe.groupby("department").agg(
            students=("student_id", "count"),
            avg_total=("total", "mean"),
            min_total=("total", "min"),
            max_total=("total", "max"),
        ).round(2),
        "gender": dataframe.groupby("gender").agg(students=("student_id", "count"), avg_percentage=("percentage", "mean")).round(2),
        "city": dataframe.groupby("city").agg(students=("student_id", "count"), avg_percentage=("percentage", "mean")).round(2),
        "department_gender": dataframe.groupby(["department", "gender"]).agg(students=("student_id", "count"), avg_percentage=("percentage", "mean")).round(2),
    }


def frequency_analysis(dataframe: pd.DataFrame) -> dict[str, pd.DataFrame | str]:
    """Produce categorical frequencies, percentages, a crosstab, and modes."""
    grade_counts = dataframe["grade"].value_counts().sort_index()
    grade_distribution = pd.DataFrame({"count": grade_counts, "percent": (grade_counts / len(dataframe) * 100).round(2)})
    department_counts = dataframe["department"].value_counts()
    return {
        "department_frequency": pd.DataFrame({"count": department_counts, "percent": (department_counts / len(dataframe) * 100).round(2)}),
        "grade_distribution": grade_distribution,
        "department_gender_crosstab": pd.crosstab(dataframe["department"], dataframe["gender"]),
        "most_common_grade": grade_counts.idxmax(),
        "least_common_grade": grade_counts.idxmin(),
    }


def sales_analysis(dataframe: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Create grouped sales tables and a revenue pivot table."""
    output = dataframe.copy()
    output["order_date"] = pd.to_datetime(output["order_date"], errors="coerce")
    output["revenue"] = output["quantity"] * output["unit_price"]
    output["month"] = output["order_date"].dt.to_period("M").astype(str)
    return {
        "data": output,
        "region": output.groupby("region").agg(total_revenue=("revenue", "sum"), average_quantity=("quantity", "mean"), orders=("order_id", "count")).round(2),
        "category": output.groupby("category").agg(total_revenue=("revenue", "sum"), average_quantity=("quantity", "mean"), orders=("order_id", "count")).round(2),
        "product": output.groupby("product").agg(total_revenue=("revenue", "sum"), average_quantity=("quantity", "mean"), orders=("order_id", "count")).round(2),
        "monthly": output.groupby("month").agg(total_revenue=("revenue", "sum"), orders=("order_id", "count")).round(2),
        "pivot": pd.pivot_table(output, values="revenue", index="region", columns="category", aggfunc="sum", fill_value=0).round(2),
    }


def merge_department_information(students: pd.DataFrame, departments: pd.DataFrame) -> pd.DataFrame:
    """Join student records to department information."""
    return students.merge(departments, on="department", how="left")
