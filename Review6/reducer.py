#!/usr/bin/env python3
import sys

current_app = None
count = 0

for line in sys.stdin:
    line = line.strip()
    app, value = line.split("\t")
    value = int(value)

    if current_app == app:
        count += value
    else:
        if current_app:
            print(f"{current_app}\t{count}")
        current_app = app
        count = value

# last key
if current_app:
    print(f"{current_app}\t{count}")

