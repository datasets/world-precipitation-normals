"""Build data/*.csv from the WMO 1991-2020 climate normals for precipitation (stations with at least
24 years of data), archive/wmo_normals_9120_PRCP_min24.csv from NOAA NCEI accession 0253808 v5.5.
Run: python3 scripts/build.py"""
import csv

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
clean = lambda s: " ".join(s.replace("_", " ").split())
tidy = lambda s: clean(s).title() if clean(s).isupper() else clean(s)  # ALL-CAPS station names to title case
num = lambda v: "" if v.strip() in ("", "-99.9") else f"{float(v):.1f}"  # -99.9 marks a missing normal

with open("archive/wmo_normals_9120_PRCP_min24.csv", encoding="latin-1", newline="") as f:
    rd = csv.reader(f)
    head = [h.strip() for h in next(rd)]
    rows = [dict(zip(head, [c.strip() for c in r])) for r in rd if len(r) == len(head)]

out = []
for r in rows:
    out.append({"station_id": r["ID"], "wigos_id": r["WIGOS_ID"], "station": tidy(r["Station"]), "country": clean(r["Country"]),
                "wmo_region": r["Rgn"], "latitude": r["Latitude"], "longitude": r["Longitude"], "elevation_m": r["Elevation"],
                "annual_mm": num(r["Annual"]), **{f"{m.lower()}_mm": num(r[m]) for m in MONTHS}})
out.sort(key=lambda r: (r["country"], r["station"], r["station_id"]))
with open("data/stations.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)

ranked = sorted((r for r in out if r["annual_mm"]), key=lambda r: -float(r["annual_mm"]))
with open("data/wettest-and-driest.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["rank_group", "rank", "station", "country", "label", "annual_mm", "station_id"])
    for i, r in enumerate(ranked[:25], 1):
        w.writerow(["wettest", i, r["station"], r["country"], f"{r['station']}, {r['country']}", r["annual_mm"], r["station_id"]])
    for i, r in enumerate(reversed(ranked[-25:]), 1):
        w.writerow(["driest", i, r["station"], r["country"], f"{r['station']}, {r['country']}", r["annual_mm"], r["station_id"]])
print(len(out), "stations;", len(ranked), "with an annual normal")
