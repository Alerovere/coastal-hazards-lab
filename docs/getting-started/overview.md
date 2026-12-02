# Overview of the exercise

## Study site

The study site is the beach of **Cavallino-Treporti**, just north-east of the Lido inlet
(Bocca di Lido), between the inlet jetty and the town of Jesolo. It is a sandy, micro-tidal
beach backed by dunes, exposed to storms from the south-east (*Scirocco*) and the
north-east (*Bora*), and flooded at times by the storm surges that cause *acqua alta* in Venice.

On 5 May 2026 the students of the 2025–2026 Master's degree field laboratory measured cross-shore beach profiles (transects) with
GNSS-RTK receivers. These profiles are the backbone of the exercise.

## Workflow

The levels and the grading are explained in {doc}`../assignment`. This table is the map of the
whole exercise.

| Step | What you do | Tool | Level | Where it is explained |
|---|---|---|---|---|
| 1 | Get the base data and install QGIS (with GRASS) | Drive, QGIS | 1 | {doc}`base-data`, {doc}`software`, {doc}`notebooks` |
| 2 | Convert the GNSS profiles from ellipsoidal heights to Genova 1942 | Excel or Python | 1 | {doc}`../fundamentals/vertical-datums` |
| 3 | Choose a storm event | notebook 01 | 1 | {doc}`../modelling/event-selection` |
| 4 | Download the waves for the event | notebook 01 | 1 | {doc}`../data/waves` |
| 5 | Download the water levels for the event | Comune di Venezia website | 1 | {doc}`../data/water-levels` |
| 6 | Compute runup, total water level and impact regime on the profiles | notebook 02, Part A | 1 | {doc}`../modelling/runup` |
| 7 | Download the LiDAR DTM tiles of the AOI and prepare the DTM | MASE portal, QGIS | 1 | {doc}`../data/lidar` |
| 8 | Map the area reached by the water on the LiDAR | QGIS (`r.lake`) | 1 | {doc}`../modelling/inundation-maps` |
| 9 | Write the report | – | all | {doc}`../reference/deliverables` |
| 10 | Download the sea-level projections for Venice | NASA tool | 2 | {doc}`../data/sea-level-rise` |
| 11 | Repeat the runup with future sea level | notebook 02, Part B | 2 | {doc}`../modelling/slr-scenario` |
| 12 | Map the area reached by the water with future sea level | QGIS (`r.lake`) | 2 | {doc}`../modelling/inundation-maps` |
| 13 | Install QBeach and XBeach | QGIS plugin | 3 | {doc}`software` |
| 14 | Merge the LiDAR with the bathymetry (provided) | notebook 03 or QGIS | 3 | {doc}`../data/bathymetry`, {doc}`../modelling/topobathy-merge` |
| 15 | Build and run an XBeach model | QBeach + XBeach | 3 | {doc}`../modelling/xbeach-qbeach` |

The step numbers are the same as in {doc}`../assignment`. The three notebooks (01 waves,
02 runup, 03 merge for XBeach) run in **Google Colab**, with nothing to install: open them from the
links on the pages of steps 4, 6 and 14 ({doc}`notebooks`). The maps are made in **QGIS**.

## The model area (AOI)

All inundation maps and the XBeach model are computed inside the same area, the **model area**
or AOI (*area of interest*), in the base data as `04_AOI/AOI_model_Cavallino.geojson`. It is a
rectangle aligned with the coast:

- **3.0 km along the coast** (azimuth 46.5°), centred on the GNSS profiles;
- **5.2 km across the coast** (towards 136.5°, i.e. south-east), from about 600 m inland to an
  offshore edge where the seabed is **deeper than −15 m** (Genova 1942). Deep enough for the
  waves of a storm to enter the XBeach model before they break.

| Corner | Longitude | Latitude | Easting (m) | Northing (m) |
|---|---|---|---|---|
| north (landward) | 12.456772 | 45.450087 | 301 131 | 5 036 098 |
| east (offshore) | 12.503617 | 45.417389 | 304 681 | 5 032 350 |
| south (offshore) | 12.476591 | 45.398192 | 302 500 | 5 030 284 |
| west (landward) | 12.429747 | 45.430879 | 298 950 | 5 034 031 |

Eastings and northings in WGS 84 / UTM zone 33N (EPSG:32633). The file is in geographic
coordinates (WGS 84): QGIS reprojects it on the fly.

## The golden rule: one vertical datum

Every dataset in this lab comes with its own vertical reference:

| Dataset | Native vertical reference |
|---|---|
| GNSS-RTK profiles | Ellipsoidal height (ETRF2000, GRS80 ellipsoid) |
| LiDAR DTM (Ministry of Environment) | Orthometric height, Genova 1942 |
| Satellite-derived bathymetry (provided) | Genova 1942 |
| Venice tide gauges | Zero Mareografico di Punta della Salute 1897 (ZMPS) |
| IPCC AR6 sea-level projections | Change relative to the 1995–2014 mean sea level |
| Wave reanalysis | (no vertical reference needed) |

Before anything goes into XBeach or py-wave-runup, **everything must be in Genova 1942**.
Most errors in coastal flooding studies come from mixing datums: an error of 24 cm (the
difference between ZMPS and Genova 1942) is as large as many storm surges you will model.

## Teamwork

Groups of 4 students (at least 3) are assigned on **Moodle**. All groups can use all the GNSS
profiles (datasets G01–G06) and model at least three of them; they can share the LiDAR, bathymetry,
wave and water-level data; each group writes its own report.
