#!/usr/bin/env python3
import sys
import csv

def time_to_seconds(t):
    h, m, s = t.split(":")
    return int(h)*3600 + int(m)*60 + int(s)

reader = csv.reader(sys.stdin)

for fields in reader:
    if fields[0] == "trip_completed_at":
        continue

    try:
        app = fields[2]
        trip_time_str = fields[9].strip()

        if trip_time_str == "":
            continue

        seconds = time_to_seconds(trip_time_str)

        print(f"{app}\t{seconds}")

    except:
        continue
