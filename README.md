# Transit Pipeline

Tracking on-time performance of NC State's Wolfline buses.

The Wolfline publishes live vehicle positions via GTFS-Realtime, but that data
isn't retained — query it and you see only the current moment. This project
polls that feed continuously, stores the history, and compares actual arrivals
against the published schedule to measure which routes run late and when.

## Status
Feed ingestion working. Postgres storage in progress.

## Data sources
- Static GTFS (schedule): Passio, NC State University
- GTFS-Realtime: https://passio3.com/ncstateuni/passioTransit/gtfs/realtime
  Note: Passio serves vehicle positions, trip updates, and alerts from a
  single endpoint rather than three separate ones.
## Setup

```bash
git clone git@github.com:kcsubram/transit-pipeline.git
cd transit-pipeline
python -m venv .venv
source .venv/Scripts/activate    # Windows (Git Bash)
source .venv/bin/activate        # macOS/Linux
pip install -r requirements.txt
python main.py
```

Windows users need `tzdata` — it's in requirements.txt, but note that
`zoneinfo` reads timezone data from the OS on Linux/macOS and from the
`tzdata` package on Windows.

## Stack
Python, PostgreSQL, dbt, Airflow, Docker
