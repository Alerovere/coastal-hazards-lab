# Coastal Hazards Lab – Cavallino-Treporti

Practical exercise for the courses *Rischi e Processi Costieri* / *Coastal Hazards and Processes*
(Ca' Foscari University of Venice).

In this lab you will model what happens to a real beach during a storm. You will:

1. pick a storm event that hit the Venetian coast (it does not need to be exceptional);
2. collect the **waves** (Copernicus Mediterranean wave reanalysis) and the **water levels**
   (Venice tide gauges) for that event;
3. build a topo-bathymetric model of the beach from **LiDAR** (onshore), a
   **satellite-derived bathymetry** (offshore, provided) and the **GNSS-RTK beach profiles**
   measured by students in May 2026;
4. run **XBeach** (through the QGIS plugin **QBeach**) to estimate beach erosion and runup;
5. run the empirical runup models of **py-wave-runup** to estimate coastal inundation on the
   GNSS profiles;
6. optionally, repeat the analysis under an **IPCC AR6 sea-level rise** scenario for Venice.

All elevations in this lab are expressed in the Italian national height system
**Genova 1942**. Converting every dataset to that system is part of the exercise.

```{note}
The data you need are **not** stored in this repository. A few base datasets are shared
in a Google Drive folder (see {doc}`getting-started/base-data`); everything else is
downloaded by you from the original sources, following the tutorials in the *Data* section.
```

```{toctree}
:maxdepth: 2
:caption: Getting started

getting-started/overview
getting-started/software
getting-started/base-data
```

```{toctree}
:maxdepth: 2
:caption: Fundamentals

fundamentals/vertical-datums
```

```{toctree}
:maxdepth: 2
:caption: Data

data/lidar
data/bathymetry
data/waves
data/water-levels
data/sea-level-rise
```

```{toctree}
:maxdepth: 2
:caption: Modelling

modelling/event-selection
modelling/xbeach-qbeach
modelling/runup
modelling/slr-scenario
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/deliverables
reference/scripts
reference/sources
```
