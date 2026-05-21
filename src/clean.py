"""Clean raw events: drop invalid rows and normalize timestamps."""
import sys
from pathlib import Path

import pandas as pd

VALID_EVENT_TYPES = frozenset({"click", "login", "purchase", "scroll", "view"})


def normalize_timestamp(value: str) -> str | None:
    ts = pd.to_datetime(value, errors="coerce")
    if pd.isna(ts):
        return None
    return ts.strftime("%Y-%m-%dT%H:%M:%S")


def main() -> None:
    raw_path, out_path = sys.argv[1], sys.argv[2]
    df = pd.read_csv(raw_path, dtype=str)

    df = df.dropna(how="any")
    for col in df.columns:
        df[col] = df[col].str.strip()
    df = df.replace("", pd.NA).dropna(how="any")

    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")
    df = df[df["duration_seconds"] > 0]
    df = df[df["event_type"].isin(VALID_EVENT_TYPES)]

    df["timestamp"] = df["timestamp"].map(normalize_timestamp)
    df = df.dropna(subset=["timestamp"])

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)


if __name__ == "__main__":
    main()
