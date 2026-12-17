"""Build data/*.csv from the WMO 1991-2020 climate normals for precipitation (stations with at least
24 years of data), archive/wmo_normals_9120_PRCP_min24.csv from NOAA NCEI accession 0253808 v5.5.
Run: python3 scripts/build.py"""
import csv

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
clean = lambda s: " ".join(s.replace("_", " ").split()).replace(" ,", ",")
tidy = lambda s: clean(s).title() if clean(s).isupper() else clean(s)  # ALL-CAPS station names to title case
num = lambda v: "" if v.strip() in ("", "-99.9") else f"{float(v):.1f}"  # -99.9 marks a missing normal

with open("archive/wmo_normals_9120_PRCP_min24.csv", encoding="utf-8", newline="") as f:
    rd = csv.reader(f)
    head = [h.strip() for h in next(rd)]
    rows = []
    for r in rd:
        if len(r) == len(head) + 1:  # "Hong_Kong, China" and "Macau, China" carry an unquoted comma
            r = r[:7] + [r[7] + "," + r[8]] + r[9:]
        assert len(r) == len(head), r[:10]
        rows.append(dict(zip(head, [c.strip() for c in r])))

def coord(v, limit):  # a few source coordinates are impossible (e.g. -98.6 latitude): leave them blank
    return v if v and abs(float(v)) <= limit else ""

def elevation(v):  # -9999 and values below the Dead Sea shore (about -430 m) are placeholders: leave them blank
    return v if v and float(v) >= -440 else ""

out = []
for r in rows:
    out.append({"station_id": r["ID"], "wigos_id": r["WIGOS_ID"], "station": tidy(r["Station"]), "country": clean(r["Country"]),
                "wmo_region": r["Rgn"], "latitude": coord(r["Latitude"], 90), "longitude": coord(r["Longitude"], 180),
                "elevation_m": elevation(r["Elevation"]),
                "annual_mm": num(r["Annual"]), **{f"{m.lower()}_mm": num(r[m]) for m in MONTHS}})
out.sort(key=lambda r: (r["country"], r["station"], r["station_id"]))
with open("data/stations.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)

# Chart labels name where the station is; "country" stays the reporting service, as WMO labels it
PLACE = {("Kosrae", "United States"): "Micronesia", ("Pohnpei Wso", "United States"): "Micronesia"}
label = lambda r: f"{r['station']}, {PLACE.get((r['station'], r['country']), r['country'])}"

ranked = sorted((r for r in out if r["annual_mm"]), key=lambda r: -float(r["annual_mm"]))
with open("data/wettest-and-driest.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["rank_group", "rank", "station", "country", "label", "annual_mm", "station_id"])
    for i, r in enumerate(ranked[:25], 1):
        w.writerow(["wettest", i, r["station"], r["country"], label(r), r["annual_mm"], r["station_id"]])
    for i, r in enumerate(reversed(ranked[-25:]), 1):
        w.writerow(["driest", i, r["station"], r["country"], label(r), r["annual_mm"], r["station_id"]])
print(len(out), "stations;", len(ranked), "with an annual normal")
