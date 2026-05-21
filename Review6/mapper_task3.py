#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for fields in reader:
    # skip header
    if fields[0] == "trip_completed_at":
        continue

    try:
        app = fields[2]
        start_time = fields[7]   # trip_start_time

        # extract year-month (YYYY-MM)
        year_month = start_time[:7]

        key = app + "_" + year_month

        print(f"{key}\t1")

    except:
        continue
