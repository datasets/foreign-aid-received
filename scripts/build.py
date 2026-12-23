#!/usr/bin/env python3
"""Build data/foreign-aid-received.csv from the World Bank's open API (CC BY 4.0).

DT.ODA.ODAT.GN.ZS: net official development assistance received, % of gross national income.
DT.ODA.ODAT.CD: the same in US dollars of the year. The aid figures are the OECD's. Standard library plus curl.
"""
import csv, json, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = 'https://api.worldbank.org/v2/'
UA = 'DataHub (datahub.io)'
SERIES = {'DT.ODA.ODAT.GN.ZS': 'share', 'DT.ODA.ODAT.CD': 'usd'}
GROUPS = {'WLD': 'World'}
NAMES = {
    'Bahamas, The': 'Bahamas', 'Congo, Dem. Rep.': 'Democratic Republic of the Congo', 'Congo, Rep.': 'Congo (Brazzaville)',
    'Egypt, Arab Rep.': 'Egypt', 'Gambia, The': 'Gambia', 'Hong Kong SAR, China': 'Hong Kong', 'Iran, Islamic Rep.': 'Iran',
    'Korea, Dem. People\'s Rep.': 'North Korea', 'Korea, Rep.': 'South Korea', 'Kyrgyz Republic': 'Kyrgyzstan', 'Lao PDR': 'Laos',
    'Macao SAR, China': 'Macao', 'Micronesia, Fed. Sts.': 'Micronesia', 'Naoero': 'Nauru', 'Slovak Republic': 'Slovakia',
    'Somalia, Fed. Rep.': 'Somalia', 'St. Kitts and Nevis': 'Saint Kitts and Nevis', 'St. Lucia': 'Saint Lucia',
    'St. Vincent and the Grenadines': 'Saint Vincent and the Grenadines', 'Syrian Arab Republic': 'Syria', 'Turkiye': 'Turkey',
    'Türkiye': 'Turkey', 'Venezuela, RB': 'Venezuela', 'Viet Nam': 'Vietnam', 'Yemen, Rep.': 'Yemen', 'Brunei Darussalam': 'Brunei',
    'Russian Federation': 'Russia', 'Sint Maarten (Dutch part)': 'Sint Maarten', "Côte d'Ivoire": "Cote d'Ivoire",
}


def get(path):
    for n in range(5):
        r = subprocess.run(['curl', '-sSfg', '-m', '180', '-A', UA, API + path], capture_output=True)
        if r.returncode == 0:
            try:
                head, body = json.loads(r.stdout)
                assert head['pages'] == 1
                return body
            except ValueError:
                pass
        time.sleep(10 * (n + 1))
    raise SystemExit(f'{path}: {r.stderr.decode()}')


def main():
    countries = {c['id'] for c in get('country?format=json&per_page=500') if c['region']['value'] != 'Aggregates'}
    rows, names = {}, {}
    for code, col in SERIES.items():
        for r in get(f'country/all/indicator/{code}?format=json&per_page=20000'):
            c = r['countryiso3code']
            if r['value'] is None or not (c in countries or c in GROUPS):
                continue
            names[c] = GROUPS.get(c) or NAMES.get(r['country']['value'], r['country']['value'])
            rows.setdefault((c, int(r['date'])), {})[col] = r['value']
    assert len(set(names.values())) == len(names)
    with open(ROOT / 'data/foreign-aid-received.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['year', 'area', 'area_code', 'area_type', 'aid_percent_of_income', 'aid_million_usd'])
        for c, y in sorted(rows, key=lambda k: (k[0] in GROUPS, names[k[0]], k[1])):
            v = rows[c, y]
            assert -20 < v.get('share', 0) < 300, (c, y, v)
            w.writerow([y, names[c], c, 'group' if c in GROUPS else 'country',
                        f"{v['share'] + 0:.2f}".replace('-0.00', '0.00') if 'share' in v else '', f"{v['usd'] / 1e6:.2f}".replace('-0.00', '0.00') if 'usd' in v else ''])
    print(len(rows), 'rows', len(names), 'areas', max(y for _, y in rows))


main()
