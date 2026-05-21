#!/usr/bin/env python3
import sys

current_app = None
total = 0
count = 0

for line in sys.stdin:
    line = line.strip()
    app, value = line.split("\t")
    value = float(value)

    if current_app == app:
        total += value
        count += 1
    else:
        if current_app:
            avg = total / count
            print(f"{current_app}\t{avg}")

        current_app = app
        total = value
        count = 1

# last key
if current_app:
    avg = total / count
    print(f"{current_app}\t{avg}")
