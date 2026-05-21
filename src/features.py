"""Add duration_minutes and weekday feature columns."""
import sys
from pathlib import Path

import pandas as pd


def main() -> None:
    in_path, out_path = sys.argv[1], sys.argv[2]
    df = pd.read_csv(in_path)
    df["duration_minutes"] = df["duration_seconds"] / 60
    df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)


if __name__ == "__main__":
    main()
