# Coastal Hazards Lab – Cavallino-Treporti

Teaching material for the practical exercise of the courses *Rischi e Processi Costieri* /
*Coastal Hazards and Processes* (Ca' Foscari University of Venice).

Students model a storm on the beach of Cavallino-Treporti (Venice): they convert GNSS-RTK beach
profiles to the Italian height system Genova 1942, collect waves (Copernicus Mediterranean
reanalysis) and water levels (Venice tide gauges), compute empirical runup with py-wave-runup and
map the area reached by the water on the LiDAR topography in QGIS (GRASS `r.lake`). Higher levels add IPCC AR6 sea-level
rise scenarios and an XBeach simulation (QGIS plugin QBeach) on a LiDAR + satellite-derived
bathymetry grid.

Students start from the page *The assignment* of the documentation (levels, deliverables
and grading).

**Documentation:** built with Sphinx from the `docs/` folder and published on Read the Docs.

## Contents

```text
docs/              documentation (Sphinx + MyST Markdown)
scripts/gee/       Google Earth Engine script for the Sentinel-2 composite
scripts/python/    command-line scripts (waves, water levels, DEM merge, runup)
notebooks/         Google Colab notebooks: 01 waves, 02 runup on the transects (+ SLR),
                   03 merge of LiDAR and bathymetry (XBeach),
                   ICESat-2 ATL24 (bathymetry, instructor)
environment.yml    conda environment for the Python scripts
```

Data are **not** stored in this repository: base data are shared with the students through
Google Drive, and everything else is downloaded from the original providers following the
tutorials.

## Acknowledgements

The GNSS-RTK beach profiles were collected on 5 May 2026 by the students of the 2025–2026
Master's degree field laboratory of Ca' Foscari University of Venice.

## Build the documentation locally

```bash
pip install -r docs/requirements.txt
sphinx-build -b html docs docs/_build/html
```

## Licence

Text and figures: CC BY 4.0. Code: MIT. Third-party data keep their own licences
(see *Reference → Data sources* in the documentation).
