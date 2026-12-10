"""Load one day of rides into the warehouse file. Everything happens in one block."""
import csv
import io

import requests

response = requests.get("http://127.0.0.1:8004/rides.csv", timeout=5)
response.raise_for_status()
with open("warehouse/rides.csv", "a", newline="") as out:
    writer = csv.writer(out)
    for row in csv.DictReader(io.StringIO(response.text)):
        if row.get("started_at", "").startswith("2026-03-02"):
            writer.writerow([row.get("ride_id"), row.get("started_at"), row.get("member_type")])
            print("wrote", row.get("ride_id"))
