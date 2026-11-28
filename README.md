# Coastal Hazards Lab – Cavallino-Treporti

Teaching material for the practical exercise of the courses *Rischi e Processi Costieri* /
*Coastal Hazards and Processes* (Ca' Foscari University of Venice).

Students model a storm on the beach of Cavallino-Treporti (Venice): they combine GNSS-RTK beach
profiles, LiDAR topography and a satellite-derived bathymetry, collect waves (Copernicus
Mediterranean reanalysis) and water levels (Venice tide gauges), run XBeach through the QGIS
plugin QBeach, compute empirical runup with py-wave-runup, and optionally add an IPCC AR6
sea-level rise scenario. All elevations are converted to the Italian height system Genova 1942.

Students start from the page *The assignment* of the documentation (levels, deliverables
and grading).

**Documentation:** built with Sphinx from the `docs/` folder and published on Read the Docs.

## Contents

```text
docs/              documentation (Sphinx + MyST Markdown)
scripts/gee/       Google Earth Engine script for the Sentinel-2 composite
scripts/python/    command-line scripts (waves, water levels, DEM merge, runup)
notebooks/         Google Colab notebooks: 01 waves, 02 runup on the transects (+ SLR),
                   ICESat-2 ATL24 (bathymetry, instructor)
environment.yml    conda environment for the Python scripts
```

Data are **not** stored in this repository: base data are shared with the students through
Google Drive, and everything else is downloaded from the original providers following the
tutorials.

## Build the documentation locally

```bash
pip install -r docs/requirements.txt
sphinx-build -b html docs docs/_build/html
```

## Licence

Text and figures: CC BY 4.0. Code: MIT. Third-party data keep their own licences
(see *Reference → Data sources* in the documentation).
