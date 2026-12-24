# Japan Tea-Growing Regions Geographic Dataset (`v1.0.0`)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-245736.svg)](LICENSE) [![Release v1.0.0](https://img.shields.io/github/v/release/carrabre/japan-tea-regions-geo-data?color=245736)](https://github.com/carrabre/japan-tea-regions-geo-data/releases/tag/v1.0.0) [![Format: GeoJSON / CSV / JSON](https://img.shields.io/badge/Formats-GeoJSON_%7C_CSV_%7C_JSON-a63a2b.svg)](#files-included)

Verified open geographic dataset mapping **19 Japanese tea-growing prefectures** across **Honshu (11)**, **Kyushu (5)**, **Shikoku (2)**, and **Okinawa (1)** — published in RFC 7946 **GeoJSON** (`EPSG:4326` / WGS 84 `[longitude, latitude]`), flat **CSV**, structured **JSON**, and a strictly source-backed **harvest calendar CSV**.

![Japan's 19 Tea-Growing Prefectures — Editorial Geographic Map](assets/19-prefecture-japan-tea-map.png)

### Release `v1.0.0` Downloads

- **Editorial Reference Map (`2000×1400` PNG):** [`19-prefecture-japan-tea-map.png`](https://github.com/carrabre/japan-tea-regions-geo-data/releases/download/v1.0.0/19-prefecture-japan-tea-map.png)
- **Printable 1-Page Atlas Card (US Letter PDF):** [`japan-tea-regions-atlas-card.pdf`](https://github.com/carrabre/japan-tea-regions-geo-data/releases/download/v1.0.0/japan-tea-regions-atlas-card.pdf)
- **Play the Daily Japan Tea Map Quiz (Guess Today's Mystery Tea Prefecture):** [prefecturestea.com/daily-japan-tea-map-quiz](https://www.prefecturestea.com/daily-japan-tea-map-quiz)
- **Interactive Web Map & Embed:** [prefecturestea.com/japanese-tea-map](https://www.prefecturestea.com/japanese-tea-map) · [Zero-Tracking Embed Map](https://www.prefecturestea.com/embed/japan-tea-map)
- **MAFF Production Explorer & Free Tea Tools:** [prefecturestea.com/data/japanese-tea-production](https://www.prefecturestea.com/data/japanese-tea-production) · [prefecturestea.com/japanese-tea-tools](https://www.prefecturestea.com/japanese-tea-tools)
- **Regions Hub (19 Prefectures by Region, Cultivars & Harvest Timing):** [prefecturestea.com/japanese-tea-regions](https://www.prefecturestea.com/japanese-tea-regions)
- **All 47 Prefecture Boundaries (CC0 GeoJSON, CSV) and Printable Maps:** [prefecturestea.com/list-of-japanese-prefectures](https://www.prefecturestea.com/list-of-japanese-prefectures) · [prefecturestea.com/printable-japan-map](https://www.prefecturestea.com/printable-japan-map)
- **Visiting Uji, Shizuoka or Yame:** [prefecturestea.com/japan-tea-travel-guide](https://www.prefecturestea.com/japan-tea-travel-guide)

---

## Files Included

| File | Records | Format & Scope |
| --- | ---: | --- |
| [`data/japan-tea-prefectures.geojson`](data/japan-tea-prefectures.geojson) | 19 | Valid RFC 7946 `FeatureCollection` (`Point` geometry in `[lon, lat]` WGS 84 order) with regional metadata, styles, cultivars, MAFF production figures, and official source URLs |
| [`data/japan-tea-prefectures.csv`](data/japan-tea-prefectures.csv) | 19 | Flat RFC 4180 CSV export matching GeoJSON 1:1 (`\|`-delimited `styles` and `cultivars`; empty cells where unspecified; zero `NaN`/`undefined`) |
| [`data/japan-tea-prefectures.json`](data/japan-tea-prefectures.json) | 19 | Structured JSON export with top-level dataset metadata and full arrays for `styles`, `cultivars`, and `source_urls` |
| [`data/shincha-harvest-calendar.csv`](data/shincha-harvest-calendar.csv) | 14 | Strictly source-backed harvest timing table: 11 spring first-flush (*shincha*) regions + 3 summer post-fermented tea regions (5 prefectures without an explicit harvest date in source records are intentionally omitted — zero invented or interpolated dates) |
| [`assets/19-prefecture-japan-tea-map.png`](assets/19-prefecture-japan-tea-map.png) | 1 | `2000×1400` editorial PNG map plotting all 19 prefectures, Okinawa inset, and 2025 MAFF surveyed producer bars |
| [`scripts/validate_data.py`](scripts/validate_data.py) | — | Zero-dependency Python 3 validator checking RFC 7946 compliance, Japan coordinate bounds (`[122..146]°E`, `[24..46]°N`), lat/lon order, and 1:1 export parity |

---

## All 19 Verified Tea-Growing Prefectures

Every guide link below resolves to a live regional reference page on Prefectures Tea. MAFF figures come from Japan's Ministry of Agriculture, Forestry and Fisheries Crop Statistics via e-Stat (`2025` annual survey for the 8 main producing prefectures; `2020` all-prefecture survey for 10 prefectures; `2015` cultivated area for Toyama).

| Prefecture | Island (Subregion) | WGS 84 (`lat, lon`) | Primary Tea Hub | Signature Styles | Latest MAFF | Key Cultivars |
| --- | --- | --- | --- | --- | ---: | --- |
| [Shizuoka (静岡)](https://www.prefecturestea.com/japanese-tea/shizuoka-tea) | Honshu (Tokai / Chubu) | `34.9756, 138.3828` | Makinohara, Kawane & Honyama | Sencha & Fukamushi Sencha | 24,100 t (2025) | Yabukita, Tsuyuhikari, Kanayamidori, Okumidori, Okuyutaka |
| [Kagoshima (鹿児島)](https://www.prefecturestea.com/japanese-tea/kagoshima-tea) | Kyushu (Southern Kyushu) | `31.5966, 130.5571` | Chiran & Tanegashima | Early Shincha, Fukamushi Sencha & Tencha | 30,000 t (2025) | Yutakamidori, Saemidori, Asatsuyu, Seimei, Kirari 31 |
| [Kyoto (京都)](https://www.prefecturestea.com/japanese-tea/uji-tea-kyoto) | Honshu (Kansai) | `34.8843, 135.7997` | Uji, Wazuka & Ujitawara | Matcha (Tencha), Gyokuro & Sencha | 2,280 t (2025) | Samidori, Gokou, Asahi, Uji Hikari, Narino |
| [Fukuoka (福岡)](https://www.prefecturestea.com/japanese-tea/yame-tea-fukuoka) | Kyushu (Northern Kyushu) | `33.2119, 130.5576` | Yame, Hoshino & Kurogi | Straw-Shaded Hon-Gyokuro & Rich Sencha | 1,850 t (2025) | Gokou, Saemidori, Yabukita, Okumidori |
| [Miyazaki (宮崎)](https://www.prefecturestea.com/japanese-tea/miyazaki-tea) | Kyushu (Southeastern Kyushu) | `32.1500, 131.4200` | Gokase & Takachiho | Pan-Fired Kamairicha & Coastal Sencha | 2,880 t (2025) | Minekaori, Takachiho, Yabukita, Sakimidori |
| [Mie (三重)](https://www.prefecturestea.com/japanese-tea/ise-tea-mie) | Honshu (Tokai / Kansai) | `34.7303, 136.5086` | Hokusei (Suzuka) & Chunansei | Kabusecha & Fukamushi Sencha | 4,860 t (2025) | Yabukita, Sayamakaori, Okumidori |
| [Nara (奈良)](https://www.prefecturestea.com/japanese-tea/yamato-tea-nara) | Honshu (Kansai) | `34.6851, 135.8048` | Yamazoe, Uda & Tsukigase | Highland Sencha, Kabusecha & Wakocha | 1,490 t (2020) | Yabukita, Okumidori, Benihikari, Zairai |
| [Saitama (埼玉)](https://www.prefecturestea.com/japanese-tea/sayama-tea-saitama) | Honshu (Kanto) | `35.8358, 139.3911` | Iruma, Tokorozawa & Sayama Hills | Sayama-bi Fired Full-Bodied Sencha | 921 t (2025) | Sayamakaori, Yabukita, Okumidori |
| [Saga (佐賀)](https://www.prefecturestea.com/japanese-tea/ureshino-tea-saga) | Kyushu (Northwestern Kyushu) | `33.0956, 129.9922` | Ureshino & Shiota River Basin | Curled Tamaryokucha (Guricha) & Kamairicha | 1,140 t (2020) | Yabukita, Saemidori, Okumidori, Sakimidori |
| [Aichi (愛知)](https://www.prefecturestea.com/japanese-tea/nishio-tea-aichi) | Honshu (Tokai / Chubu) | `34.8619, 137.0619` | Nishio & Anjo (Yahagi River) | Stone-Milled Matcha & Trellis-Shaded Tencha | 744 t (2020) | Samidori, Okumidori, Yabukita |
| [Shiga (滋賀)](https://www.prefecturestea.com/japanese-tea/asamiya-tea-shiga) | Honshu (Kansai) | `34.9189, 136.0772` | Asamiya (Shigaraki, Koka City) | Aromatic Mountain Sencha & Omi-cha | 549 t (2020) | Yabukita, Okumidori, Zairai |
| [Kumamoto (熊本)](https://www.prefecturestea.com/japanese-tea/kumamoto-tea) | Kyushu (Central Kyushu) | `32.8031, 130.7079` | Hitoyoshi-Kuma, Yabe & Minamata | Tamaryokucha, Kamairicha & Organic Wakocha | 1,140 t (2025) | Yabukita, Okumidori, Minekaori, Benifuuki |
| [Ishikawa (石川)](https://www.prefecturestea.com/japanese-tea/kaga-bocha-ishikawa) | Honshu (Hokuriku) | `36.5613, 136.6562` | Kanazawa & Kaga | Kaga Bocha (Roasted Stem Hojicha) | 1 t (2020) | Yabukita |
| [Tokushima (徳島)](https://www.prefecturestea.com/japanese-tea/awa-bancha-tokushima) | Shikoku (Eastern Shikoku) | `33.8906, 134.4094` | Kamikatsu & Naka | Awa Bancha (Lactic-Fermented Tea) | 118 t (2020) | — |
| [Kochi (高知)](https://www.prefecturestea.com/japanese-tea/goishicha-kochi) | Shikoku (Southern Shikoku) | `33.7667, 133.6667` | Otoyo & Upper Yoshino River | Goishicha (Twice-Fermented Squares) & Tosa-cha | 168 t (2020) | — |
| [Toyama (富山)](https://www.prefecturestea.com/japanese-tea/batabata-cha-toyama) | Honshu (Hokuriku) | `36.9478, 137.5542` | Asahi Town (Hirugaya) | Batabata-cha (Whisked Post-Fermented Kurocha) | 2 ha (2015) | — |
| [Okinawa (沖縄)](https://www.prefecturestea.com/japanese-tea/sanpin-cha-okinawa) | Okinawa (Ryukyu Islands) | `26.3344, 127.8056` | Naha & Oku (Kunigami Village) | Sanpin-cha (Jasmine Tea) & Oku First-Flush Sencha | 24 t (2020) | Yabukita, Yutakamidori |
| [Niigata (新潟)](https://www.prefecturestea.com/japanese-tea/murakami-tea-niigata) | Honshu (Hokuriku / Shinetsu) | `38.2236, 139.4800` | Murakami City | Northern-Limit Green Tea & Yukiguni Kocha | 8 t (2020) | — |
| [Ibaraki (茨城)](https://www.prefecturestea.com/japanese-tea/sashima-tea-ibaraki) | Honshu (Northern Kanto) | `36.0467, 139.8886` | Sashima Plateau (Koga, Bando & Sakai) | Sashima Fukamushi Sencha & Hand-Rolled Temomi-cha | 260 t (2020) | — |

---

## Reproducible Loading Examples

### Python (`geopandas` or standard-library `json`)

```python
import geopandas as gpd

url = "https://raw.githubusercontent.com/carrabre/japan-tea-regions-geo-data/main/data/japan-tea-prefectures.geojson"
gdf = gpd.read_file(url)
print(gdf[["prefecture", "island", "maff_aracha_tonnes", "geometry"]].head())
```

Zero-dependency Python 3 (`json` + `urllib`):

```python
import json
import urllib.request

url = "https://raw.githubusercontent.com/carrabre/japan-tea-regions-geo-data/main/data/japan-tea-prefectures.geojson"
with urllib.request.urlopen(url) as resp:
    fc = json.load(resp)

for feat in fc["features"]:
    lon, lat = feat["geometry"]["coordinates"]
    p = feat["properties"]
    print(f"{p['prefecture']:10s}  {lat:7.4f}N, {lon:8.4f}E  — {p['signature_tea']}")
```

### R (`sf`)

```r
library(sf)

url <- "https://raw.githubusercontent.com/carrabre/japan-tea-regions-geo-data/main/data/japan-tea-prefectures.geojson"
tea_regions <- st_read(url, quiet = TRUE)
print(tea_regions[, c("prefecture", "island", "maff_aracha_tonnes", "signature_tea")])
```

### JavaScript / Leaflet.js

```javascript
const url =
  "https://raw.githubusercontent.com/carrabre/japan-tea-regions-geo-data/main/data/japan-tea-prefectures.geojson";

const map = L.map("map").setView([34.5, 136.0], 5);
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "&copy; OpenStreetMap contributors",
}).addTo(map);

fetch(url)
  .then((res) => res.json())
  .then((geojson) => {
    L.geoJSON(geojson, {
      onEachFeature: (feature, layer) => {
        const p = feature.properties;
        layer.bindPopup(
          `<strong>${p.prefecture} (${p.prefecture_ja})</strong><br/>` +
            `${p.signature_tea}<br/>` +
            `<a href="${p.url}" target="_blank" rel="noopener">Prefecture guide &rarr;</a>`
        );
      },
    }).addTo(map);
  });
```

---

## Validation

Run the included zero-dependency Python 3 validator from the repository root:

```bash
python3 scripts/validate_data.py
```

---

## Companion Open-Data Repositories & Live Tools (`CC-BY-4.0` Suite)

This repository is part of the **Prefectures Tea** 9-repo open-data & tools suite (8 `CC-BY-4.0` datasets + `MIT` MCP server):

- **Daily Japan Tea Map Quiz (Guess Today's Mystery Tea Prefecture):** [prefecturestea.com/daily-japan-tea-map-quiz](https://www.prefecturestea.com/daily-japan-tea-map-quiz)
- **Interactive Japanese Tea Map & Zero-Tracking Embed:** [prefecturestea.com/japanese-tea-map](https://www.prefecturestea.com/japanese-tea-map) · [prefecturestea.com/embed/japan-tea-map](https://www.prefecturestea.com/embed/japan-tea-map)
- **Caffeine Half-Life & Sleep Cutoff Calculator:** [prefecturestea.com/caffeine-half-life-calculator](https://www.prefecturestea.com/caffeine-half-life-calculator)
- **Daily Caffeine Higher or Lower — Zero-Kanji 5-Round Game:** [prefecturestea.com/daily-caffeine-quiz](https://www.prefecturestea.com/daily-caffeine-quiz)
- **All Free Japanese Tea Tools & Zero-Tracking Embeds:** [prefecturestea.com/japanese-tea-tools](https://www.prefecturestea.com/japanese-tea-tools)

| Repository | Format & Deliverables | Interactive Companion |
| :--- | :--- | :--- |
| **[`carrabre/japan-tea-regions-geo-data`](https://github.com/carrabre/japan-tea-regions-geo-data)** *(this repo)* | 19 verified Japanese tea prefectures as RFC 7946 GeoJSON/CSV/JSON, 14-row Shincha harvest calendar & PNG/PDF atlas (`CC-BY-4.0`, [`v1.0.0`](https://github.com/carrabre/japan-tea-regions-geo-data/releases/tag/v1.0.0)) | [Interactive Tea Map](https://www.prefecturestea.com/japanese-tea-map) · [Daily Map Quiz](https://www.prefecturestea.com/daily-japan-tea-map-quiz) · [Embed Map](https://www.prefecturestea.com/embed/japan-tea-map) |
| **[`carrabre/japanese-tea-production-data`](https://github.com/carrabre/japanese-tea-production-data)** | 100-year MAFF tea production, tencha output, Kyoto price ratios & export CSV/JSON + Colab notebook | [Data Explorer](https://www.prefecturestea.com/data/japanese-tea-production) · [Embed Charts](https://www.prefecturestea.com/embed/tea-production-chart) |
| **[`carrabre/caffeine-half-life-and-sleep-data`](https://github.com/carrabre/caffeine-half-life-and-sleep-data)** | EFSA 2h/4h/8h caffeine half-life decay matrix, 31-drink bedtime cutoff CSV/JSON, Python 3 CLI & PNG/PDF wall chart (`CC-BY-4.0`, [`v1.0.0`](https://github.com/carrabre/caffeine-half-life-and-sleep-data/releases/tag/v1.0.0)) | [Half-Life Calculator](https://www.prefecturestea.com/caffeine-half-life-calculator) · [Embed Half-Life](https://www.prefecturestea.com/embed/caffeine-half-life) |
| **[`carrabre/japanese-tea-brewing-and-caffeine-data`](https://github.com/carrabre/japanese-tea-brewing-and-caffeine-data)** | Verified brewing, caffeine, cultivar & matcha latte CSV/JSON + printable kitchen cheat-sheet PNG & PDF | [Brew Calculator](https://www.prefecturestea.com/japanese-tea-brew-calculator) · [Caffeine Calculator](https://www.prefecturestea.com/japanese-tea-caffeine-calculator) · [Embed Caffeine](https://www.prefecturestea.com/embed/caffeine-calculator) |
| **[`carrabre/japanese-tea-kanji-anki`](https://github.com/carrabre/japanese-tea-kanji-anki)** | 91-card Japanese tea label kanji Anki deck (`.apkg`) + CSV/TSV/JSON | [Label Quiz](https://www.prefecturestea.com/japanese-tea-label-quiz) · [Label Decoder](https://www.prefecturestea.com/japanese-tea-label-decoder) |
| **[`carrabre/japan-konbini-tea-pocket-guide`](https://github.com/carrabre/japan-konbini-tea-pocket-guide)** | 13 verified PET bottle teas JSON/CSV + `1080×1920` lock-screen PNG & printable pocket PDF | [Bottled Tea Guide](https://www.prefecturestea.com/learn/japanese-bottled-tea-guide) |
| **[`carrabre/coffee-to-matcha-21-day-taper`](https://github.com/carrabre/coffee-to-matcha-21-day-taper)** | Printable 21-day coffee-to-matcha taper tracker PDF, visual checklist & caffeine CSV | [Switch Planner](https://www.prefecturestea.com/coffee-to-matcha-switch-planner) · [Half-Life Calculator](https://www.prefecturestea.com/caffeine-half-life-calculator) |
| **[`carrabre/japanese-green-tea-cafe-operations-kit`](https://github.com/carrabre/japanese-green-tea-cafe-operations-kit)** | Café & restaurant sencha lb/kg yields, 1–5 gal cold-brew batches, cost-per-cup CSV/JSON & US FDA compliance (`CC-BY-4.0`) | [Wholesale Hub](https://www.prefecturestea.com/wholesale) · [Embed Calculator](https://www.prefecturestea.com/embed/wholesale-calculator) |
| **[`carrabre/prefectures-tea-mcp`](https://github.com/carrabre/prefectures-tea-mcp)** | Free zero-key MCP server, CLI & Agent Skill for caffeine half-life, brewing, kanji & MAFF stats (`MIT`) | [All Tools & Embeds](https://www.prefecturestea.com/japanese-tea-tools) · [`llms.txt`](https://www.prefecturestea.com/llms.txt) |

**Hosted MCP & Japan Travel Planning Tools:** Keyless Streamable HTTP Japan Maps MCP at `https://www.prefecturestea.com/mcp/japan-maps` (4 map & prefecture tools) · [Agents & MCP Directory](https://www.prefecturestea.com/agents) · [Japan Travel Tools Hub](https://www.prefecturestea.com/japan-travel-tools) · [2027 Japan Hotel Tax Calculator](https://www.prefecturestea.com/japan-hotel-tax-calculator-2027)

**Free Printables & Machine-Readable Index on Prefectures Tea:** [Printable Tea Charts](https://www.prefecturestea.com/printable-tea-charts) · [Printable Japan Maps](https://www.prefecturestea.com/printable-japan-map) · [Seamless Japanese Patterns](https://www.prefecturestea.com/japanese-patterns) · [All Interactive Tools](https://www.prefecturestea.com/japanese-tea-tools) · [MAFF Open Data Explorer](https://www.prefecturestea.com/data/japanese-tea-production) · [`llms.txt`](https://www.prefecturestea.com/llms.txt) · [`ai-catalog.json`](https://www.prefecturestea.com/.well-known/ai-catalog.json)

---

## Sources, Attribution & License

- **License:** Creative Commons Attribution 4.0 International ([`CC-BY-4.0`](LICENSE)).
- **Source Data Attribution:** Original Japanese government crop statistics (MAFF Crop Statistics via e-Stat) are published under [Japan's Public Data License 1.0 (PDL 1.0)](https://www.digital.go.jp/resources/open_data/public_data_license_v1.0), compatible with `CC-BY-4.0`. Regional style surveys and prefectural agricultural notices are credited in [`NOTICE`](NOTICE) and in per-prefecture `source_urls` inside `data/japan-tea-prefectures.geojson` and `data/japan-tea-prefectures.json`.
- **Citation & Package Metadata:** See [`CITATION.cff`](CITATION.cff), [`datapackage.json`](datapackage.json), and [`.zenodo.json`](.zenodo.json).

```text
Carrabre, Alex (2026). Japan Tea-Growing Regions Geographic Dataset (19 Prefectures) (v1.0.0).
Prefectures Tea. https://github.com/carrabre/japan-tea-regions-geo-data (CC-BY-4.0).
```
