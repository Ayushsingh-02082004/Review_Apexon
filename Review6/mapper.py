#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for fields in reader:
    if len(fields) < 3:
        continue

    if fields[0] == "trip_completed_at":
        continue

    try:
        trip_date = fields[0]
        trip_status = fields[1]
        app = fields[2]

        if trip_status.strip().upper() == "COMPLETED":
            print(f"{app}\t1")

    except:
        continue
