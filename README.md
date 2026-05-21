# Event Pipeline (DSC 190 Assignment 07)

Reproducible multi-stage DVC pipeline for cleaning and featurizing event logs,
plus a Marimo report notebook.

## Setup

```bash
uv sync
dvc repro
```

## Pipeline

1. **clean** — `data/raw/events.csv` → `data/clean/events.csv`
2. **transform** — adds `date` column → `data/transformed/events.csv`
3. **features** — adds `duration_minutes` and `weekday` → `data/features/events.csv`

## Report

```bash
uv run marimo edit notebooks/report.py
```
