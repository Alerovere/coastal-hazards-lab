# Base data (shared folder)

A few datasets were produced specifically for this course and are shared in a Google Drive
folder. The link is given by the instructor on the course page (Moodle). The folder is read-only:

- for the work in **QGIS**, download it to your computer and keep its structure;
- for the **notebooks**, copy the files you need into your own Drive folder `coastal_lab`
  ({doc}`notebooks`).

```text
RPC_Coastal_Lab_Data/
├── 01_GNSS_profiles/      GNSS-RTK beach profiles, 5 May 2026 (G01–G06)
├── 02_benchmark/          GNSS measurements on the IGM benchmark at Punta della Salute
├── 03_bathymetry/         bathymetry of the model area, Genova 1942 (GeoTIFF)
└── 04_AOI/                model area for the inundation maps and XBeach (GeoJSON)
```

Everything else (LiDAR, waves, water levels, sea-level projections) you download yourself,
following the pages of steps 4, 5, 7 and 10.

## 01 – GNSS-RTK beach profiles

Six CSV files, one per survey team of the field day (`G01_2026-05-05_GNSS_RTK.csv` …
`G06_…`), exported from Emlid Flow. The profiles were measured on 5 May 2026 by the students of the 2025–2026 Master's degree field laboratory
of Ca' Foscari University of Venice. Each file contains one or more cross-shore profiles; the profile number is in
the point name (e.g. `transetto 2 p14` = profile 2, point 14).

**How they were measured.** A Reach base station was set up on the beach and connected via
NTRIP to the EUREF permanent station **VEN1** (Venice, mount point `VEN100ITA0`), which
broadcasts its coordinates in ETRF2000. The rovers (Reach RS+, RS2+, RS3) received RTK
corrections from the base by radio. All points are fixed solutions (`FIX`).

The columns you need:

| Column | Meaning |
|---|---|
| `Name` | Point name (profile and point number) |
| `Description` | Notes taken in the field (only some datasets) |
| `Longitude`, `Latitude` | Geographic coordinates, ETRF2000 (decimal degrees) |
| `Ellipsoidal height` | Height above the GRS80 ellipsoid at ground level (antenna height already removed), m |
| `Easting RMS`, `Northing RMS`, `Elevation RMS` | Precision estimated by the receiver, m |
| `Solution status` | RTK solution (`FIX` = ambiguities fixed, cm precision) |
| `Averaging start` | Date and time of the measurement |
| `Base …` | Position of the base station used for the corrections |

```{important}
`Ellipsoidal height` is **not** a height above sea level: on the beach it is about 43–48 m.
Converting it to Genova 1942 is your first task ({doc}`../fundamentals/vertical-datums`).
```

## 02 – Benchmark at Punta della Salute

On 20 March 2026 the GNSS rover was placed seven times on the IGM levelling benchmark
**0170#_D01_003#, PUNTA DELLA DOGANA (Collegamento mareografo)**, point C1 (CSO, a bolt on the
wall facing the tide gauge of Punta della Salute), using the same RTK correction source (VEN1).

The file `benchmark_PuntaSalute_GNSS.csv` contains the seven measurements, and
`benchmark_figure.png` shows how the benchmark links the different reference surfaces.
The official heights of the benchmark are given in {doc}`../fundamentals/vertical-datums`.

## 03 – Bathymetry

`bathy_AOI_G42_UTM33_10m.tif`: the seabed of the model area in **Genova 1942** (m, negative below
the datum), UTM zone 33N, 10 m, one band; no data (−9999) on land and outside the AOI. It merges a
satellite-derived bathymetry near the shore, ICESat-2 satellite lidar within 1.5 km from shore and
EMODnet offshore. The folder also contains the input data (`inputs/`), the script
`bathy_merge.py`, two figures and `README_bathymetry.md`. How it was obtained, and its limits, are
explained in {doc}`../data/bathymetry`.

## 04 – Model area

`AOI_model_Cavallino.geojson`: the **model area** (see {doc}`overview`), where all inundation maps
are computed and XBeach is run. Geographic coordinates (WGS 84).

## Licence and citation

The GNSS data were collected by the students of the 2025–2026 Master's degree field laboratory
and are shared for teaching purposes only. Cite third-party data as indicated in {doc}`../reference/sources`.
