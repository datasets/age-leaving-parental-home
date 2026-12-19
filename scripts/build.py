"""Build data/age-leaving-parental-home.csv from Eurostat yth_demo_030 (archive/raw/, run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

One row per country (or aggregate) and year with the estimated average age at which young people leave the parental
household, for everyone, men and women, and Eurostat's break-in-series flag. Stops on an unknown geography code.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"AT": "Austria", "BA": "Bosnia and Herzegovina", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia",
         "DE": "Germany", "DK": "Denmark", "EA21": "Euro area (21 countries)", "EE": "Estonia", "EL": "Greece", "ES": "Spain",
         "EU27_2020": "European Union (27 countries)", "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary",
         "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "ME": "Montenegro",
         "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway", "PL": "Poland", "PT": "Portugal",
         "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom",
         "CH": "Switzerland", "IS": "Iceland", "AL": "Albania", "XK": "Kosovo"}
COL = {"T": "average_age", "M": "average_age_men", "F": "average_age_women"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


by = {}
for r in csv.DictReader(open(ROOT / "archive" / "raw" / "yth_demo_030.csv", newline="", encoding="utf-8")):
    if r["unit"] != "AVG" or r["freq"] != "A":
        continue
    if r["geo"] not in NAMES:
        fail(f"unknown geo {r['geo']}")
    row = by.setdefault((r["geo"], r["TIME_PERIOD"]), {"year": r["TIME_PERIOD"], "geo": r["geo"], "country": NAMES[r["geo"]], "break_in_series": ""})
    row[COL[r["sex"]]] = r["OBS_VALUE"]
    if "b" in r["OBS_FLAG"]:
        row["break_in_series"] = "true"
rows = sorted(by.values(), key=lambda r: (r["country"], r["year"]))
FIELDS = ["year", "geo", "country", "average_age", "average_age_men", "average_age_women", "break_in_series"]
with open(ROOT / "data" / "age-leaving-parental-home.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(rows)
print(f"data/age-leaving-parental-home.csv: {len(rows)} rows, {len({r['geo'] for r in rows})} areas, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")
