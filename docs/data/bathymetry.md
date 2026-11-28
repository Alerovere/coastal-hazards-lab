# Satellite-derived bathymetry (offshore)

*Level 3 (XBeach).*

There is no public high-resolution survey of the nearshore seabed in front of
Cavallino-Treporti. The offshore part of the XBeach model therefore uses a
**satellite-derived bathymetry** (SDB), computed by the instructor and provided in the shared
folder (`03_bathymetry/`). You do **not** need to recompute it, but you must understand how it
was made and what its limits are. All scripts are in this repository, so you can reproduce it.

## The method in one picture

```text
Sentinel-2 images (2020–2026, June–September)          ICESat-2 ATL24 lidar photons
        │  Google Earth Engine                                  │  SlideRule (Python)
        ▼                                                       ▼
 cloud/glint-free multi-year composite         seabed elevations along tracks, Genova 1942
 (12 bands, 10 m, UTM 33N)                      split into training and validation tracks
        └───────────────────────┬───────────────────────────────┘
                                ▼
                 Bathymetrix-AI (machine-learning SDB)
                                ▼
            Seabed elevation grid, Genova 1942, 10 m, UTM 33N
```

## Step 1 – Sentinel-2 composite (Google Earth Engine)

Script: `scripts/gee/S2_composite_Lido_Jesolo.js`
(open <https://code.earthengine.google.com>, paste the script, *Run*).

What it does:

- selects all Sentinel-2 L2A images of June–September 2020–2026 over the AOI;
- masks clouds with **Cloud Score+** and sun-glint/whitecaps pixel by pixel (SWIR band B11);
- discards whole images with too much glint (median B8 over water) or turbidity (median B5
  over water), or with less than 60% of the water visible;
- computes the **30th percentile** of each band, which favours the clearest days;
- exports a 12-band GeoTIFF (B1…B12), the number of valid observations per pixel, a CSV with
  the decision for every image, and the AOI as GeoJSON.

## Step 2 – ICESat-2 seabed photons (calibration data)

Notebook: `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` (runs on Google Colab).

**ICESat-2** is a NASA satellite carrying a green photon-counting lidar. Its official
bathymetry product **ATL24** classifies each photon as sea surface (class 41), seabed (class 40)
or other, and corrects the seabed heights for refraction. The notebook:

1. extracts all ATL24 photons inside the AOI through the NASA **SlideRule** service
   (free; a GitHub login is required since November 2026);
2. keeps the seabed photons and converts their ellipsoidal heights to Genova 1942 with the
   same benchmark correction used for the GNSS profiles ({doc}`../fundamentals/vertical-datums`);
3. splits the data into **training** (70%) and **validation** (30%) **by track**, not by
   photon: neighbouring photons on the same track are almost identical, so splitting them
   would give an over-optimistic validation.

## Step 3 – Bathymetrix-AI

The Sentinel-2 composite and the ICESat-2 training photons are fed to Bathymetrix-AI, which
learns the relation between seabed elevation and reflectance and applies it to every water
pixel. The validation tracks are used to estimate the error.

## Reproduce it yourself (optional)

**Sentinel-2 composite**

1. Sign up for Google Earth Engine (free for education and research):
   <https://earthengine.google.com>, and create a Cloud project when asked.
2. In Google Drive create the folder `GEE_Bathymetry_Inputs` (the exports go there).
3. Open the Code Editor <https://code.earthengine.google.com>, paste
   `scripts/gee/S2_composite_Lido_Jesolo.js` and press **Run**.
4. In the Console look at the number of images per relative orbit; optionally set `ORBIT` to
   the orbit with most images and run again. Use the chart of B8/B5 over water to tune
   `SCENE_MAX_NIR` and `SCENE_MAX_B5`.
5. If the Console reports *User memory limit exceeded*, set `SHOW_CHART = false`: the exports run
   on Google's batch servers, which have higher limits.
6. Open the **Tasks** tab and press **RUN** on each export (composite, valid-count, date table, AOI).

**ICESat-2 photons**

1. Open `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` in Google Colab
   (*File → Upload notebook*).
2. *Runtime → Run all*. When SlideRule asks for it, log in with your GitHub account (the notebook
   prints a link and a code).
3. In section 2 the notebook counts the ATL24 granules in the AOI and in a larger box over the
   northern Adriatic: if there are none in the AOI, the tracks miss the area or no seabed was
   detected.
4. The last cells save `…_training.csv` and `…_validation.csv`, download them or copy them to Drive.

## Limits you must discuss in your report

- **Optical depth limit.** Light must reach the seabed and come back. The northern Adriatic is
  turbid, especially near river mouths (Sile, Piave) and the lagoon inlets; reliable depths are
  limited to the first few metres. Deeper pixels are extrapolations.
- **Time mixing.** The composite mixes six summers and many tide levels; it represents an
  average seabed, not the seabed on the day of your storm.
- **Sandbars and the inlet.** Mobile bars and the dredged Lido inlet channel change faster than
  any multi-year product can capture.
- **Resolution.** 10 m pixels smooth out bars and troughs that matter for wave breaking.

The validation error reported with the bathymetry file is the number to carry into your
uncertainty analysis.
