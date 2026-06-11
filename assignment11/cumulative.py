"""
Assignment 11 Task 2: Plot cumulative revenue over time using Pandas.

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
            o.order_id,
            ROUND(SUM(l.quantity * p.price), 2) AS total_price
        FROM orders AS o
        JOIN line_items AS l
          ON o.order_id = l.order_id
        JOIN products AS p
          ON l.product_id = p.product_id
        GROUP BY o.order_id
        ORDER BY o.order_id;
    """

    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query(query, conn)

    df["cumulative"] = df["total_price"].cumsum()

    print("Order totals with cumulative revenue:")
    print(df.head(10))
    print(df.tail(10))

    ax = df.plot(
        x="order_id",
        y="cumulative",
        kind="line",
        marker="o",
        figsize=(10, 6),
        title="Cumulative Revenue by Order ID",
    )
    ax.set_xlabel("Order ID")
    ax.set_ylabel("Cumulative Revenue ($)")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
