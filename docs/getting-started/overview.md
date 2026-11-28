# Overview of the exercise

## Study site

The study site is the beach of **Cavallino-Treporti**, just north-east of the Lido inlet
(Bocca di Lido), between the inlet jetty and the town of Jesolo. It is a sandy, micro-tidal
beach backed by dunes, exposed to storms from the south-east (*Scirocco*) and the
north-east (*Bora*), and flooded at times by the storm surges that cause *acqua alta* in Venice.

On 5 May 2026 students of the course measured cross-shore beach profiles (transects) with
GNSS-RTK receivers. These profiles are the backbone of the exercise.

## Workflow

The levels and the grading are explained in {doc}`../assignment`. This table is the map of the
whole exercise.

| Step | What you do | Tool | Level | Where it is explained |
|---|---|---|---|---|
| 1 | Get the base data (and, for Level 3, install the software) | Drive; QGIS | 1 (3) | {doc}`base-data`, {doc}`software` |
| 2 | Convert the GNSS profiles from ellipsoidal heights to Genova 1942 | Excel or Python | 1 | {doc}`../fundamentals/vertical-datums` |
| 3 | Choose a storm event | notebook 01 | 1 | {doc}`../modelling/event-selection` |
| 4 | Download the waves for the event | notebook 01 | 1 | {doc}`../data/waves` |
| 5 | Download the water levels for the event | Comune di Venezia website | 1 | {doc}`../data/water-levels` |
| 6 | Compute runup, total water level and impact regime on your profiles | notebook 02, Part A | 1 | {doc}`../modelling/runup` |
| 7 | Download the sea-level projections for Venice | NASA tool | 2 | {doc}`../data/sea-level-rise` |
| 8 | Repeat the runup with future sea level | notebook 02, Part B | 2 | {doc}`../modelling/slr-scenario` |
| 9 | Download the LiDAR DTM and get the bathymetry (provided) | QGIS | 3 | {doc}`../data/lidar`, {doc}`../data/bathymetry` |
| 10 | Build and run an XBeach model with QBeach | QGIS + QBeach | 3 | {doc}`../modelling/xbeach-qbeach` |
| 11 | Write the report | – | all | {doc}`../reference/deliverables` |

The two notebooks run in **Google Colab** (nothing to install): open them from the links on the
pages of steps 4 and 6.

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

Work in the same groups that measured the profiles in May (G01–G06), or in groups assigned
by the instructor. Each group models **its own profiles**, but all groups can share the
LiDAR, bathymetry, wave and water-level data.
