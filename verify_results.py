"""Check the reported cell means without extracting the supplementary archive."""

import csv
from io import TextIOWrapper
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

ARCHIVE = Path(__file__).with_name("Supplementary_File_S1.zip")


def records(archive, name):
    with archive.open(f"Reproduction/Extension/{name}.csv") as stream:
        yield from csv.DictReader(TextIOWrapper(stream, encoding="utf-8"))


def index(rows, methods, count):
    values = {}
    for row in rows:
        if row["method"] not in methods:
            continue
        key = row["cell"], row["method"]
        if key in values:
            raise ValueError(f"Repeated cell and method: {key}")
        values[key] = row
    cells = sorted({cell for cell, _ in values})
    if len(cells) != count or len(values) != count * len(methods):
        raise ValueError(f"Expected {count} cells with all methods present")
    return cells, values


def check(label, value, expected):
    result = f"{value:.{len(expected.split('.')[1])}f}"
    if result != expected:
        raise ValueError(f"{label}: got {result}, expected {expected}")
    print(f"{label}: {result}")


def main():
    with ZipFile(ARCHIVE) as archive:
        damaged = archive.testzip()
        if damaged:
            raise ValueError(f"CRC failure: {damaged}")
        paired = [r for r in records(archive, "method_comparison")
                  if r["observed"] == "250" and r["snr"] == "30"
                  and r["subset"] in {"development", "previous_test"}]
        cells, scores = index(paired, ["convex", "ranked"], 8)
        for metric, scale, expected in [("mse", 1, "-0.000197"),
                                        ("height_ae", 1000, "5.26")]:
            delta = mean(float(scores[c, "convex"][metric]) -
                         float(scores[c, "ranked"][metric]) for c in cells)
            check(f"Convex minus ranked, {metric}", delta * scale, expected)

        capacity = [r for r in records(archive, "capacity_retention_comparison")
                    if r["subset"] == "new_nasa"]
        targets = {"convex": "1.27", "peak_compensated": "1.19", "recent": "1.03"}
        cells, scores = index(capacity, targets, 6)
        for method, expected in targets.items():
            error = mean(float(scores[c, method]["retention_ae_pp"]) for c in cells)
            check(f"Capacity-retention MAE (pp), {method}", error, expected)


if __name__ == "__main__":
    main()
