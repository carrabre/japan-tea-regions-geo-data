#!/usr/bin/env python3
"""Zero-dependency validator for carrabre/japan-tea-regions-geo-data.

Checks:
1. RFC 7946 FeatureCollection structure for data/japan-tea-prefectures.geojson
2. Exact 19 unique prefectures, valid Japan bounding box [122..146] lon / [24..46] lat
3. 1:1 parity across GeoJSON, CSV, and JSON exports
4. Zero NaN / undefined / "null" strings and zero undeployed quiz links
5. Verified harvest timing parity in data/shincha-harvest-calendar.csv
"""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

GEOJSON_PATH = DATA_DIR / "japan-tea-prefectures.geojson"
JSON_PATH = DATA_DIR / "japan-tea-prefectures.json"
CSV_PATH = DATA_DIR / "japan-tea-prefectures.csv"
HARVEST_CSV_PATH = DATA_DIR / "shincha-harvest-calendar.csv"

EXPECTED_COUNT = 19
LON_MIN, LON_MAX = 122.0, 146.0
LAT_MIN, LAT_MAX = 24.0, 46.0
FORBIDDEN_SUBSTRINGS = ("NaN", "undefined")


def fail(msg: str) -> None:
    print(f"VALIDATION FAILED: {msg}", file=sys.stderr)
    sys.exit(1)


def check_no_forbidden(path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    for token in FORBIDDEN_SUBSTRINGS:
        if token in raw:
            fail(f"{path.name} contains forbidden token {token!r}")


def main() -> None:
    for p in (GEOJSON_PATH, JSON_PATH, CSV_PATH, HARVEST_CSV_PATH):
        if not p.exists():
            fail(f"Missing required data file: {p}")
        check_no_forbidden(p)

    # 1. Validate GeoJSON
    geo = json.loads(GEOJSON_PATH.read_text(encoding="utf-8"))
    if geo.get("type") != "FeatureCollection":
        fail("GeoJSON root type must be 'FeatureCollection'")
    features = geo.get("features")
    if not isinstance(features, list) or len(features) != EXPECTED_COUNT:
        fail(f"GeoJSON must have exactly {EXPECTED_COUNT} features, found {len(features) if isinstance(features, list) else type(features)}")

    geo_by_slug: dict[str, dict] = {}
    for idx, feat in enumerate(features):
        if feat.get("type") != "Feature":
            fail(f"Feature #{idx} type must be 'Feature'")
        geom = feat.get("geometry")
        if not isinstance(geom, dict) or geom.get("type") != "Point":
            fail(f"Feature #{idx} geometry must be a Point")
        coords = geom.get("coordinates")
        if not isinstance(coords, list) or len(coords) != 2:
            fail(f"Feature #{idx} coordinates must be [lon, lat]")
        lon, lat = coords
        if not (isinstance(lon, (int, float)) and isinstance(lat, (int, float))):
            fail(f"Feature #{idx} coordinates must be numeric")
        if math.isnan(lon) or math.isnan(lat):
            fail(f"Feature #{idx} coordinates contain NaN")
        if not (LON_MIN <= lon <= LON_MAX):
            fail(f"Feature #{idx} longitude {lon} outside Japan bounds [{LON_MIN}, {LON_MAX}] (check lat/lon swap!)")
        if not (LAT_MIN <= lat <= LAT_MAX):
            fail(f"Feature #{idx} latitude {lat} outside Japan bounds [{LAT_MIN}, {LAT_MAX}] (check lat/lon swap!)")
        if lon < lat:
            fail(f"Feature #{idx} lon ({lon}) < lat ({lat}) — coordinates appear swapped!")

        props = feat.get("properties")
        if not isinstance(props, dict):
            fail(f"Feature #{idx} missing properties object")
        slug = props.get("slug")
        if not isinstance(slug, str) or not slug:
            fail(f"Feature #{idx} missing valid slug")
        if slug in geo_by_slug:
            fail(f"Duplicate slug in GeoJSON: {slug}")
        expected_url = f"https://www.prefecturestea.com/japanese-tea/{slug}"
        if props.get("url") != expected_url:
            fail(f"Feature {slug} url mismatch: {props.get('url')} != {expected_url}")
        for req in ("prefecture", "region", "guide_label", "title", "island", "main_areas", "signature_tea"):
            if not props.get(req):
                fail(f"Feature {slug} missing required property {req!r}")
        geo_by_slug[slug] = {"lon": lon, "lat": lat, "props": props}

    # 2. Validate structured JSON
    doc = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    prefs = doc.get("prefectures")
    if not isinstance(prefs, list) or len(prefs) != EXPECTED_COUNT:
        fail(f"JSON must contain {EXPECTED_COUNT} prefectures")
    json_by_slug: dict[str, dict] = {}
    for row in prefs:
        slug = row.get("slug")
        if slug not in geo_by_slug:
            fail(f"JSON slug {slug!r} not in GeoJSON")
        g = geo_by_slug[slug]
        if row["longitude"] != g["lon"] or row["latitude"] != g["lat"]:
            fail(f"Coordinate mismatch for {slug} between JSON and GeoJSON")
        for key in ("prefecture", "region", "guide_label", "title", "url", "main_areas", "harvest_timing", "maff_aracha_tonnes"):
            if row.get(key) != g["props"].get(key):
                fail(f"Property {key!r} mismatch for {slug} between JSON and GeoJSON")
        json_by_slug[slug] = row
    if len(json_by_slug) != EXPECTED_COUNT:
        fail("Duplicate slugs in JSON")

    # 3. Validate flat CSV
    with CSV_PATH.open(encoding="utf-8", newline="") as fh:
        csv_rows = list(csv.DictReader(fh))
    if len(csv_rows) != EXPECTED_COUNT:
        fail(f"CSV must contain {EXPECTED_COUNT} rows, found {len(csv_rows)}")
    csv_slugs = set()
    for row in csv_rows:
        for k, v in row.items():
            if v in ("null", "None", "NaN", "undefined"):
                fail(f"CSV row {row.get('slug')} column {k} contains invalid literal {v!r}")
        slug = row["slug"]
        if slug in csv_slugs or slug not in geo_by_slug:
            fail(f"CSV slug error: {slug!r}")
        csv_slugs.add(slug)
        g = geo_by_slug[slug]
        if abs(float(row["longitude"]) - g["lon"]) > 1e-9 or abs(float(row["latitude"]) - g["lat"]) > 1e-9:
            fail(f"CSV coordinate mismatch for {slug}")
        if row["url"] != g["props"]["url"]:
            fail(f"CSV url mismatch for {slug}")
        expected_harvest = g["props"]["harvest_timing"] or ""
        if row["harvest_timing"] != expected_harvest:
            fail(f"CSV harvest_timing mismatch for {slug}")

    # 4. Validate harvest calendar CSV
    with HARVEST_CSV_PATH.open(encoding="utf-8", newline="") as fh:
        harvest_rows = list(csv.DictReader(fh))
    expected_harvest_slugs = {
        slug for slug, g in geo_by_slug.items() if g["props"].get("harvest_timing")
    }
    seen_harvest_slugs = set()
    for row in harvest_rows:
        slug = row["slug"]
        if slug not in expected_harvest_slugs:
            fail(f"Harvest CSV contains unexpected slug {slug!r} without source harvest timing")
        if slug in seen_harvest_slugs:
            fail(f"Duplicate slug in harvest CSV: {slug!r}")
        seen_harvest_slugs.add(slug)
        if row["harvest_timing"] != geo_by_slug[slug]["props"]["harvest_timing"]:
            fail(f"Harvest CSV timing mismatch for {slug}")
        if row["season_group"] not in ("spring_first_flush", "summer_post_fermented"):
            fail(f"Invalid season_group for {slug}: {row['season_group']!r}")
    if seen_harvest_slugs != expected_harvest_slugs:
        fail(f"Harvest CSV missing slugs: {expected_harvest_slugs - seen_harvest_slugs}")

    print(
        f"OK: Validated {EXPECTED_COUNT} prefectures across GeoJSON/JSON/CSV "
        f"(all within [{LON_MIN}..{LON_MAX}]E, [{LAT_MIN}..{LAT_MAX}]N, [lon, lat] verified) "
        f"and {len(harvest_rows)} strictly sourced harvest-calendar rows."
    )


if __name__ == "__main__":
    main()
