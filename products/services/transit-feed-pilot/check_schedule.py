"""Report four bounded static GTFS checks for one agency-local date."""
import argparse
import csv
import hashlib
import io
import json
import zipfile
from collections import Counter
from datetime import date
from pathlib import Path

MAX_UNCOMPRESSED = 16 * 1024 * 1024

def table(archive, name, columns, optional=False):
    matches = [item for item in archive.infolist() if item.filename == name]
    if optional and not matches:
        return None
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {name}")
    if matches[0].file_size > MAX_UNCOMPRESSED:
        raise ValueError(f"{name} exceeds the uncompressed file limit")
    with archive.open(matches[0]) as raw:
        with io.TextIOWrapper(raw, encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            fields = reader.fieldnames or []
            if len(set(fields)) != len(fields) or not set(columns).issubset(fields):
                raise ValueError(f"Invalid or missing headers in {name}")
            rows = []
            for record, row in enumerate(reader, start=2):
                if None in row or None in row.values() or any(not row[key] for key in columns):
                    raise ValueError(f"Invalid row in {name}, CSV record {record}")
                rows.append(row)
            return rows

def schedule_report(payload, day):
    weekday = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")[day.weekday()]
    service_date = day.strftime("%Y%m%d")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        routes = table(archive, "routes.txt", ("route_id",))
        trips = table(archive, "trips.txt", ("route_id", "trip_id", "service_id"))
        times = table(archive, "stop_times.txt", ("trip_id", "stop_sequence"))
        calendar = table(archive, "calendar.txt", ("service_id", "start_date", "end_date", weekday), optional=True)
        exceptions = table(archive, "calendar_dates.txt", ("service_id", "date", "exception_type"), optional=True)
    if calendar is None and exceptions is None:
        raise ValueError("At least one calendar file is required")
    active = {row["service_id"] for row in calendar or []
              if row["start_date"] <= service_date <= row["end_date"] and row[weekday] == "1"}
    overrides = set()
    for row in exceptions or []:
        if row["date"] != service_date:
            continue
        service = row["service_id"]
        kind = row["exception_type"]
        if kind not in {"1", "2"} or service in overrides:
            raise ValueError(f"Invalid or repeated exception on {service_date} for {service}")
        overrides.add(service)
        if kind == "1":
            active.add(service)
        else:
            active.discard(service)
    trip_ids = {row["trip_id"] for row in trips}
    route_ids = {row["route_id"] for row in routes}
    missing_routes = [(row["trip_id"], row["route_id"]) for row in trips if row["route_id"] not in route_ids]
    missing_trips = [(row["trip_id"], row["stop_sequence"]) for row in times if row["trip_id"] not in trip_ids]
    keys = Counter()
    for row in times:
        sequence = row["stop_sequence"]
        if not sequence.isascii() or not sequence.isdecimal():
            raise ValueError(f"Invalid stop_sequence for {row['trip_id']}")
        keys[row["trip_id"], int(sequence)] += 1
    repeated = [(trip, sequence, count) for (trip, sequence), count in keys.items() if count > 1]
    return {
        "archive_sha256": hashlib.sha256(payload).hexdigest(),
        "agency_local_service_date": day.isoformat(),
        "counts": {
            "missing_route_references": len(missing_routes),
            "missing_trip_references": len(missing_trips),
            "repeated_stop_time_keys": len(repeated),
            "active_trip_count": sum(row["service_id"] in active for row in trips),
        },
        "examples": {
            "trips_without_routes": missing_routes[:5],
            "stop_times_without_trips": missing_trips[:5],
            "repeated_keys_with_occurrences": repeated[:5],
        },
        "limits": "Bounded checks only. Active count is trip rows. No full GTFS validation, agency time-zone inference, stop reference checks or live service verification.",
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("agency_local_date", type=date.fromisoformat)
    args = parser.parse_args()
    try:
        with args.archive.open("rb") as source:
            payload = source.read(1024 * 1024 + 1)
        if len(payload) > 1024 * 1024:
            raise ValueError("ZIP exceeds the 1 MiB input limit")
        print(json.dumps(schedule_report(payload, args.agency_local_date), indent=2))
    except (OSError, ValueError, RuntimeError, csv.Error, zipfile.BadZipFile) as error:
        parser.exit(2, f"Cannot report: {error}\n")

if __name__ == "__main__":
    main()
