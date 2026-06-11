"""
Assignment 11 Task 1: Plot employee revenue using Pandas and Matplotlib.

Expected run location:
    python-assignment11/assignment11

Expected database location:
    python-assignment11/db/lesson.db
"""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def find_database_path() -> Path:
    candidates = [
        os.environ.get("LESSON_DB_PATH"),
        "../db/lesson.db",
        "db/lesson.db",
        "../../db/lesson.db",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return Path(candidate)
    return Path("../db/lesson.db")


def main() -> None:
    db_path = find_database_path()
    if not db_path.exists():
        raise FileNotFoundError(
            f"Could not find lesson.db at {db_path}. "
            "Copy the db folder from python_homework into python-assignment11."
        )

    query = """
        SELECT
            e.last_name,
            SUM(p.price * l.quantity) AS revenue
        FROM employees AS e
        JOIN orders AS o
          ON e.employee_id = o.employee_id
        JOIN line_items AS l
          ON o.order_id = l.order_id
        JOIN products AS p
          ON l.product_id = p.product_id
        GROUP BY e.employee_id, e.last_name
        ORDER BY revenue DESC;
    """

    with sqlite3.connect(db_path) as conn:
        employee_results = pd.read_sql_query(query, conn)

    print("Employee revenue results:")
    print(employee_results)

    ax = employee_results.plot(
        x="last_name",
        y="revenue",
        kind="bar",
        legend=False,
        figsize=(10, 6),
        color="skyblue",
        title="Revenue by Employee",
    )
    ax.set_xlabel("Employee Last Name")
    ax.set_ylabel("Revenue ($)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
