# Scripts in this repository

| File | Language / platform | What it does | Page |
|---|---|---|---|
| `scripts/gee/S2_composite_Lido_Jesolo.js` | Google Earth Engine | Sentinel-2 multi-year composite for the bathymetry | {doc}`../data/bathymetry` |
| `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` | Python, Google Colab | ICESat-2 ATL24 seabed photons, Genova 1942, training/validation split | {doc}`../data/bathymetry` |
| `scripts/python/download_waves.py` | Python | Copernicus Mediterranean wave reanalysis at a point → CSV | {doc}`../data/waves` |
| `scripts/python/water_levels.py` | Python | Venice tide-gauge CSV → UTC, Genova 1942, event window, merge with waves | {doc}`../data/water-levels` |
| `scripts/python/merge_dem.py` | Python | Merge GNSS, LiDAR and bathymetry rasters into one elevation grid | {doc}`../modelling/xbeach-qbeach` |
| `scripts/python/runup_transects.py` | Python | Empirical runup, total water level and storm impact regime on the profiles | {doc}`../modelling/runup` |

All Python scripts print their options with `--help`.

## Repository layout

```text
coastal-hazards-lab/
├── docs/              this documentation (Sphinx, Read the Docs)
├── scripts/
│   ├── gee/           Google Earth Engine scripts
│   └── python/        command-line Python scripts
├── notebooks/         Jupyter / Colab notebooks
└── environment.yml    conda environment for the Python scripts
```

Data are not stored in the repository: see {doc}`../getting-started/base-data`.
