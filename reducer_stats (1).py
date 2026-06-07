#!/usr/bin/env python3
import sys
import math

values = []

for line in sys.stdin:
    try:
        key, val = line.strip().split("\t")
        val = float(val)
        values.append(val)
    except:
        continue

# Basic stats
count = len(values)
_sum = sum(values)
_min = min(values) if count else 0
_max = max(values) if count else 0
mean = _sum / count if count else 0

# Median
values_sorted = sorted(values)
mid = count // 2
if count % 2 == 1:
    median = values_sorted[mid]
else:
    median = (values_sorted[mid - 1] + values_sorted[mid]) / 2 if count > 1 else 0

# Std deviation
variance = sum((x - mean) ** 2 for x in values) / count if count else 0
stddev = math.sqrt(variance)

print("Count:", count)
print("Sum:", _sum)
print("Min:", _min)
print("Max:", _max)
print("Mean:", mean)
print("Median:", median)
print("StdDev:", stddev)
