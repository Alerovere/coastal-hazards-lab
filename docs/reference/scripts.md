# Scripts in this repository

| File | Language / platform | What it does | Page |
|---|---|---|---|
| `scripts/gee/S2_composite_Lido_Jesolo.js` | Google Earth Engine | Sentinel-2 multi-year composite for the bathymetry | {doc}`../data/bathymetry` |
| `notebooks/01_waves_Copernicus_MedSea.ipynb` | Python, Google Colab | Wave climate, storm list, return levels and event time series at Cavallino | {doc}`../data/waves` |
| `notebooks/02_runup_transects.ipynb` | Python, Google Colab | Water level to Genova 1942, runup ensemble, impact regime and inundation on the profiles; Part B with IPCC AR6 sea-level rise | {doc}`../modelling/runup`, {doc}`../modelling/slr-scenario` |
| `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` | Python, Google Colab | ICESat-2 ATL24 seabed photons, Genova 1942, training/validation split | {doc}`../data/bathymetry` |
| `scripts/python/download_waves.py` | Python | Copernicus Mediterranean wave reanalysis at a point → CSV | {doc}`../data/waves` |
| `scripts/python/water_levels.py` | Python | Venice tide-gauge CSV → UTC, Genova 1942, event window, merge with waves | {doc}`../data/water-levels` |
| `scripts/python/merge_dem.py` | Python | Merge LiDAR and bathymetry rasters into one elevation grid for XBeach | {doc}`../modelling/xbeach-qbeach` |
| `scripts/python/runup_transects.py` | Python | Empirical runup, total water level and storm impact regime on the profiles | {doc}`../modelling/runup` |

All Python scripts print their options with `--help`. The two numbered notebooks are the
recommended route for Levels 1 and 2; the scripts do the same core steps from the command line.

Open a notebook in Colab directly from GitHub:
`https://colab.research.google.com/github/Alerovere/coastal-hazards-lab/blob/main/notebooks/<name>.ipynb`,
then *File → Save a copy in Drive*.

## Repository layout

```text
coastal-hazards-lab/
├── docs/              this documentation (Sphinx, Read the Docs)
├── scripts/
│   ├── gee/           Google Earth Engine scripts
│   └── python/        command-line Python scripts
├── notebooks/         Google Colab notebooks (waves, runup, ICESat-2)
└── environment.yml    conda environment for the Python scripts
```

Data are not stored in the repository: see {doc}`../getting-started/base-data`.
