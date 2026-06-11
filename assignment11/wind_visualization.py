"""
Assignment 11 Task 3: Interactive Plotly visualization using the wind dataset.

This script:
- Loads the Plotly wind dataset
- Prints the first and last 10 rows
- Converts the strength column into a numeric float column
- Creates an interactive scatter plot
- Saves the result as wind.html
"""

from __future__ import annotations

import re
from pathlib import Path

import plotly.express as px
import plotly.data as pldata


def strength_to_float(value: object) -> float | None:
    """
    Convert wind strength values into floats.

    Examples:
    - "0-1" becomes 0.5
    - "1-2" becomes 1.5
    - "6+" becomes 6.0

    For ranges, the midpoint is used.
    """
    if value is None:
        return None

    text = str(value).strip()
    numbers = re.findall(r"\d+(?:\.\d+)?", text)

    if not numbers:
        return None

    values = [float(number) for number in numbers]
    return sum(values) / len(values)


def main() -> None:
    df = pldata.wind(return_type="pandas")

    print("First 10 rows:")
    print(df.head(10))

    print("\nLast 10 rows:")
    print(df.tail(10))

    df["strength_float"] = df["strength"].apply(strength_to_float)

    print("\nCleaned strength values:")
    print(df[["strength", "strength_float"]].drop_duplicates().sort_values("strength_float"))

    fig = px.scatter(
        df,
        x="strength_float",
        y="frequency",
        color="direction",
        hover_data=["strength", "direction", "frequency"],
        title="Wind Strength vs. Frequency by Direction",
        labels={
            "strength_float": "Wind Strength (numeric midpoint)",
            "frequency": "Frequency",
            "direction": "Direction",
            "strength": "Original Strength Label",
        },
    )

    output_path = Path("wind.html")
    fig.write_html(output_path, auto_open=True)
    print(f"Saved interactive chart to {output_path.resolve()}")


if __name__ == "__main__":
    main()
