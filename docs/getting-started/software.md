# Software and accounts

## Accounts (all free)

| Account | Needed for | Link |
|---|---|---|
| Copernicus Marine | Wave reanalysis download | <https://data.marine.copernicus.eu/register> |
| Google (university account is fine) | Base data on Google Drive; optional: Google Earth Engine and Colab to reproduce the bathymetry | <https://earthengine.google.com> |
| GitHub | Optional: reproduce the ICESat-2 step with SlideRule | <https://github.com> |

## QGIS and QBeach

1. Install **QGIS** (version 3 or later; the long-term release is recommended):
   <https://qgis.org/download/>.
2. In QGIS open *Plugins → Manage and Install Plugins*, search for **QBeach** and install it.
   Full instructions are in the QBeach documentation:
   <https://qbeach.readthedocs.io/en/latest/gettingstarted/installation.html>.

## XBeach

QBeach prepares the model files, but the model itself runs outside QGIS. QBeach writes files
for **XBeach version 1.24.6057 ("Halloween")**. Download the pre-compiled executable for your
operating system from Deltares: <https://oss.deltares.nl/web/xbeach/release-and-source>.

The QBeach page *Launch XBeach* explains how to run it on Windows and Linux:
<https://qbeach.readthedocs.io/en/latest/runamodel/launchxbeach.html>.

## Python

The scripts in this repository need a few Python packages. The simplest way is
[Miniforge](https://github.com/conda-forge/miniforge) (or Anaconda):

```bash
git clone https://github.com/Alerovere/coastal-hazards-lab.git
cd coastal-hazards-lab
conda env create -f environment.yml
conda activate coastal-lab
```

If you prefer pip:

```bash
pip install numpy pandas matplotlib xarray netcdf4 rasterio pyproj copernicusmarine py-wave-runup
```

```{tip}
Everything in Python can also be done on Google Colab: upload the script, run
`!pip install copernicusmarine py-wave-runup rasterio` in the first cell, and go.
```

## Checklist before the first lab session

- [ ] QGIS opens and the QBeach panel is visible
- [ ] The XBeach executable runs (it prints its version and stops if launched without input)
- [ ] `python -c "import py_wave_runup, copernicusmarine"` gives no error
- [ ] You can log in to the Copernicus Marine Data Store
- [ ] You have access to the shared Google Drive folder
