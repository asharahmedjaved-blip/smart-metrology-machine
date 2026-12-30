"""Compare the prototype with the caliper readings in thesis Table 5."""
import csv
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("measurements.csv").open(newline="") as stream:
    trials = list(csv.DictReader(stream))
values = [float(t["machine_mm"]) for t in trials]
errors = [v - float(t["reference_mm"]) for v, t in zip(values, trials)]
for t, error in zip(trials, errors):
    print(f"Trial {t['trial']}: {error:+.3f} mm")
print(f"Mean difference: {mean(errors):+.4f} mm")
print(f"Reading range: {max(values) - min(values):.3f} mm")
