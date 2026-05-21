"""Add a date column derived from the normalized timestamp."""
import sys
from pathlib import Path

import pandas as pd


def main() -> None:
    in_path, out_path = sys.argv[1], sys.argv[2]
    df = pd.read_csv(in_path)
    df["date"] = pd.to_datetime(df["timestamp"]).dt.strftime("%Y-%m-%d")
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)


if __name__ == "__main__":
    main()
