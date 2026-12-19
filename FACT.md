# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/age-leaving-parental-home.csv')))
y=[x for x in r if x['year']=='2025' and x['geo'] not in ('EU27_2020','EA21')]
s=sorted((float(x['average_age']), x['country']) for x in y); print(s[:2], s[-5:])
print([(x['year'], x['average_age'], x['average_age_men'], x['average_age_women']) for x in r if x['geo']=='EU27_2020' and x['year'] in ('2002','2025')])
print([(x['country'], round(float(x['average_age_men'])-float(x['average_age_women']),1)) for x in y if x['geo']=='MK'], len(r), len({x['geo'] for x in r}))
PY
```

Expected: 2025 Finland 21.3, Denmark 21.8; Spain 30.2, Italy 30.2, Greece 30.9, Slovakia 30.9, Croatia 31.5. EU 2002 26.5, 2025 26.3 (men 27.2, women 25.5). North Macedonia men-women gap 6.0. 777 rows, 36 areas.
