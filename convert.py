#!/usr/bin/env python3
"""Convert registered_vehicle_maintenance_workshops.csv to JSON for fast loading."""

import csv
import json
from pathlib import Path

# Compact keys for smaller JSON and faster parsing
COLUMN_MAP = {
    "Registration Number": "reg",
    "Name of Company (Traditional Chinese)": "nameZh",
    "Name of Company (English)": "name",
    "Area (Traditional Chinese)": "areaZh",
    "Area (English)": "area",
    "District (Traditional Chinese)": "districtZh",
    "District (English)": "district",
    "Business Address (Traditional Chinese)": "addressZh",
    "Business Address (English)": "address",
    "Telephone Number": "tel",
    "Workshop Type": "type",
    "Service Scope": "scope",
    "Expiry Date": "expiry",
    "Review Status": "review",
    "Latitude": "lat",
    "Longitude": "lng",
    "Types of Vehicles Serviced (Traditional Chinese)": "vehiclesZh",
    "Types of Vehicles Serviced (English)": "vehicles",
    "Types of Services Provided by the Workshop (Traditional Chinese)": "servicesZh",
    "Types of Services Provided by the Workshop (English)": "services",
    "Sundays (Open)": "sunOpen",
    "Sundays (Closed)": "sunClosed",
    "Mondays (Open)": "monOpen",
    "Mondays (Closed)": "monClosed",
    "Tuesdays (Open)": "tueOpen",
    "Tuesdays(Closed)": "tueClosed",
    "Wednesdays (Open)": "wedOpen",
    "Wednesdays(Closed)": "wedClosed",
    "Thursdays (Open)": "thuOpen",
    "Thursdays(Closed)": "thuClosed",
    "Fridays (Open)": "friOpen",
    "Fridays (Closed)": "friClosed",
    "Saturdays (Open)": "satOpen",
    "Saturdays (Closed)": "satClosed",
    "Public Holidays (Open)": "phOpen",
    "Public Holidays (Closed)": "phClosed",
    "Statutory Holidays (Open)": "shOpen",
    "Statutory Holidays (Closed)": "shClosed",
    "Opening Hours": "hours",
}


def main():
    base = Path(__file__).parent.parent
    csv_path = base / "registered_vehicle_maintenance_workshops.csv"
    json_path = base / "car" / "workshops.json"

    workshops = []
    with open(csv_path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            item = {}
            for col, val in row.items():
                key = COLUMN_MAP.get(col, col)
                item[key] = val.strip() if val else ""
            workshops.append(item)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(workshops, f, ensure_ascii=False, separators=(",", ":"))

    print(f"Converted {len(workshops)} workshops to {json_path}")


if __name__ == "__main__":
    main()
