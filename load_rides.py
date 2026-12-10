
"""Load one day of rides into the warehouse file."""

import argparse
import csv
import io

import requests

REQUIRED = ["ride_id", "started_at", "member_type"]


def read_source(source):
    """Read CSV text from a URL or local file."""
    if source.startswith("http"):
        response = requests.get(source, timeout=5)
        response.raise_for_status()
        return response.text

    with open(source, encoding="utf-8") as f:
        return f.read()


def parse_rides(text):
    """Parse CSV text and check required columns."""
    reader = csv.DictReader(io.StringIO(text))

    missing = [column for column in REQUIRED
               if column not in (reader.fieldnames or [])]

    if missing:
        raise ValueError(
            f"missing required column(s): {', '.join(missing)}"
        )

    return list(reader)


def select_day(rows, day):
    """Keep only rides from the requested day."""
    return [
        row for row in rows
        if row["started_at"].startswith(day)
    ]


def write_rows(rows, out_path):
    """Append selected rides to the warehouse file."""
    with open(out_path, "a", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)

        for row in rows:
            writer.writerow([row[column] for column in REQUIRED])
            print("wrote", row["ride_id"])


def run(source, day, out_path):
    """Read, parse, select and write rides."""
    rows = select_day(parse_rides(read_source(source)), day)
    write_rows(rows, out_path)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--source",
        default="http://127.0.0.1:8004/rides.csv"
    )
    parser.add_argument("--date", required=True)
    parser.add_argument("--out", default="warehouse/rides.csv")

    args = parser.parse_args()

    run(args.source, args.date, args.out)
