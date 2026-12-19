Young people left their parents' home at 21 in Finland and at 31 and a half in Croatia in 2025; the EU average, 26, has barely moved in twenty years. The average age at which young people leave the parental home in each European country, every year since 2000, for men and women. From Eurostat, updated annually.

## What stands out

- **A ten-year gap across Europe.** Young people left home at 21.3 on average in Finland and 21.8 in Denmark in 2025, but at 30.9 in Greece and Slovakia and 31.5 in Croatia. Italy and Spain were both at 30.2.
- **Little change for the EU as a whole.** The EU average was 26.5 in 2002 and 26.3 in 2025 (across a 2021 survey break).
- **Men stay longer.** Across the EU, men left home at 27.2 and women at 25.5 in 2025; the gap was 6 years in North Macedonia.

## Data

### data/age-leaving-parental-home.csv

One row per country or aggregate and year, 2000-2025 (777 rows, 36 areas including the EU and the euro area): estimated average age of leaving the parental household for everyone, men and women, and Eurostat's break-in-series flag. Coverage of individual countries and years varies.

## Caveats

- **An estimate.** Eurostat derives the age from the EU Labour Force Survey: it is the age at which 50% of young people no longer live with their parents, not a count of moves.
- **Breaks in series.** Where flagged, a change in the survey makes years before and after less comparable (e.g. Sweden).

## Source and licence

Source: Eurostat, "Estimated average age of young persons leaving the parental household by sex" (yth_demo_030), https://ec.europa.eu/eurostat/databrowser/view/yth_demo_030/default/table, downloaded 19 December 2026.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as for Eurostat data. Please credit Eurostat.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks the table each month, rebuilds the CSV when Eurostat updates it (once a year) and commits it after the data gate passes.
