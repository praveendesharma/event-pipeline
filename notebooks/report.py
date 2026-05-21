import marimo

__generated_with = "0.23.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md("""
    # Event duration distribution

    Histogram of event durations (minutes) from the DVC features stage.
    """)
    return


@app.cell
def _():
    from pathlib import Path

    import matplotlib.pyplot as plt
    import pandas as pd

    return Path, pd, plt


@app.cell
def _(Path, pd, plt):
    data_path = Path(__file__).resolve().parent.parent / "data" / "features" / "events.csv"
    events = pd.read_csv(data_path)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(events["duration_minutes"], bins=30, edgecolor="black", alpha=0.75)
    ax.set_xlabel("duration_minutes")
    ax.set_ylabel("count")
    ax.set_title("Distribution of event durations")
    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
