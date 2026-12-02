# Software and accounts

## Accounts (all free)

| Account | Needed for | Link |
|---|---|---|
| Copernicus Marine | Wave reanalysis download | <https://data.marine.copernicus.eu/register> |
| Google (university account is fine) | Google Colab for the notebooks; base data on Google Drive; optional: Google Earth Engine to reproduce the bathymetry | <https://colab.research.google.com> |
| GitHub | Optional: reproduce the ICESat-2 step with SlideRule | <https://github.com> |

## QGIS (all levels)

QGIS is needed from Level 1, for the inundation maps; QBeach and XBeach only for Level 3 (see
{doc}`../assignment`). Install **QGIS** version 3 or later (the long-term release, LTR, is recommended):
<https://qgis.org/download/>. QGIS is the only software QBeach needs.

The inundation maps use the GRASS tool `r.lake`. Open *Processing → Toolbox* and search
`r.lake`: if it appears under **GRASS**, you are ready. If it does not, open
*Plugins → Manage and Install Plugins → Installed* and tick **GRASS Processing Provider** (in older
versions: *Settings → Options → Processing → Providers*, activate GRASS). If there is no GRASS
provider at all, reinstall QGIS with GRASS: the standalone installer for Windows includes it; on
Linux install also the GRASS plugin package of your distribution (`qgis-plugin-grass` on
Debian/Ubuntu); on macOS, if GRASS is missing, use a computer of the university labs.

## QBeach

[QBeach](https://qbeach.readthedocs.io/en/latest/) is a QGIS plugin to build XBeach models
from map layers. Its documentation is the reference for everything that follows: read at least
*Getting started* and the *User guide* (BathyBuilder, ModelMaker, ResultsWrangler) before the
modelling session.

QBeach is published as an **experimental** plugin, so QGIS hides it until you allow
experimental plugins.

**Option A – from the QGIS plugin repository (recommended)**

1. Open *Plugins → Manage and Install Plugins… → Settings*.
2. Tick **Show also Experimental Plugins**.
3. Go to the *All* tab, search for **QBeach** and select it.
4. Click **Install Experimental Plugin**.

**Option B – from a ZIP file** (if the repository is not reachable, e.g. behind a proxy)

1. Go to <https://github.com/JTMelly/QBeach>, click the green **Code** button and choose
   *Download ZIP*.
2. In QGIS open *Plugins → Manage and Install Plugins… → Install from ZIP*.
3. Select the downloaded file and click **Install Plugin**.

Full instructions, including how to keep a development copy of the plugin:
<https://qbeach.readthedocs.io/en/latest/gettingstarted/installation.html>.

After installation, check that the QBeach panel opens from the *Plugins* menu or toolbar.

## XBeach

QBeach prepares the model files, but **XBeach itself runs outside QGIS**. The files written by
QBeach are designed for **XBeach version 1.24.6057 ("Halloween")**
(<https://qbeach.readthedocs.io/en/latest/gettingstarted/requirements.html>).

- **Windows:** download the pre-compiled XBeach from Deltares
  (<https://oss.deltares.nl/web/xbeach/release-and-source>), unzip it, copy all its files into the
  folder with the model files exported by QBeach and run `xbeach.exe` there.
- **Linux:** XBeach must be compiled from source; the QBeach page *Launch XBeach* links two
  guides, the official XBeach manual and a step-by-step guide by the Sea Level Group of Ca' Foscari.
- **macOS:** no pre-compiled build is provided. Use a Windows PC (for example in the university
  computer labs) for the XBeach runs, or compile it following the Linux guides. QGIS and QBeach
  themselves work on macOS, so you can prepare the model on your Mac and run it elsewhere.

After every run, look in the model folder for the log, warning and error text files: they are
written whether the run finishes or crashes. How to launch a model:
<https://qbeach.readthedocs.io/en/latest/runamodel/launchxbeach.html>.

## Python

The notebooks 01, 02 and 03 need no installation: they run in
[Google Colab](https://colab.research.google.com) and install what they need in their first
cell. You only need a Google account and a (free) Copernicus Marine account. How to open them,
save your own copy and run them: {doc}`notebooks`.

If you prefer to run the notebooks or the command-line scripts on your computer, the simplest
way is [Miniforge](https://github.com/conda-forge/miniforge) (or Anaconda):

```bash
git clone https://github.com/Alerovere/coastal-hazards-lab.git
cd coastal-hazards-lab
conda env create -f environment.yml
conda activate coastal-lab
```

If you prefer pip:

```bash
pip install numpy pandas matplotlib scipy xarray netcdf4 openpyxl windrose rasterio pyproj \
            copernicusmarine py-wave-runup
```

## Checklist before the first lab session

All levels:

- [ ] You can open a notebook in Google Colab and save a copy in your Drive
- [ ] You can log in to the Copernicus Marine Data Store
- [ ] You have access to the shared Google Drive folder with the base data
- [ ] QGIS opens and `r.lake` appears in the Processing Toolbox (GRASS)

Level 3 only:

- [ ] The QBeach panel is visible in QGIS
- [ ] You know where you will run XBeach (Windows executable, compiled Linux build, or a lab PC)
