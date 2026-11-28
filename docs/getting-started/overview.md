# Overview of the exercise

## Study site

The study site is the beach of **Cavallino-Treporti**, just north-east of the Lido inlet
(Bocca di Lido), between the inlet jetty and the town of Jesolo. It is a sandy, micro-tidal
beach backed by dunes, exposed to storms from the south-east (*Scirocco*) and the
north-east (*Bora*), and flooded at times by the storm surges that cause *acqua alta* in Venice.

On 5 May 2026 students of the course measured cross-shore beach profiles (transects) with
GNSS-RTK receivers. These profiles are the backbone of the exercise.

## Workflow

| Step | What you do | Where it is explained |
|---|---|---|
| 1 | Install the software and get the base data | {doc}`software`, {doc}`base-data` |
| 2 | Convert the GNSS profiles from ellipsoidal heights to Genova 1942 | {doc}`../fundamentals/vertical-datums` |
| 3 | Download the LiDAR DTM for the onshore part of the model | {doc}`../data/lidar` |
| 4 | Get the offshore bathymetry (provided) and understand how it was made | {doc}`../data/bathymetry` |
| 5 | Choose a storm event | {doc}`../modelling/event-selection` |
| 6 | Download waves and water levels for the event | {doc}`../data/waves`, {doc}`../data/water-levels` |
| 7 | Build and run an XBeach model with QBeach | {doc}`../modelling/xbeach-qbeach` |
| 8 | Compute runup and total water level on your profiles | {doc}`../modelling/runup` |
| 9 | (Optional) Add a sea-level rise scenario and repeat 7–8 | {doc}`../modelling/slr-scenario` |
| 10 | Write the report | {doc}`../reference/deliverables` |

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
