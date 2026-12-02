# Satellite-derived bathymetry (offshore)

```{admonition} At a glance
:class: note
Level 3 · **nothing to compute**: the bathymetry is provided

**You need:** –

**You get:** `03_bathymetry/bathy_AOI_G42_UTM33_10m.tif` in the base data. Read this page to know how it was made and how accurate it is
```

There is no public high-resolution survey of the nearshore seabed in front of
Cavallino-Treporti. The offshore part of the XBeach model therefore uses a
**merged bathymetry**: a satellite-derived bathymetry (SDB) near the shore, ICESat-2 satellite
lidar depths within 1.5 km from shore and the EMODnet compilation of surveys offshore. It was computed by the instructor and is provided in the
shared folder (`03_bathymetry/bathy_AOI_G42_UTM33_10m.tif`), for the model area only, together with its input data, the script that builds it
(`bathy_merge.py`) and a README. You do **not** need to recompute it, but you must understand how it
was made and what its limits are. All scripts are in this repository, so you can reproduce it.

```{figure} ../_static/bathymetry_AOI_map.png
:width: 85%
:align: center

The bathymetry provided for the model area (`03_bathymetry/bathy_AOI_G42_UTM33_10m.tif`):
seabed elevation in m Genova 1942, selected isobaths, 10 m grid, UTM 33N. Land in beige.
```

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
       SDB: good near the shore, saturates at about −4 m in this turbid water
                                ▼
  merge: SDB detail near shore + ICESat-2 profile (< 1.5 km) + EMODnet DTM offshore
                                ▼
     bathy_AOI_G42_UTM33_10m.tif – seabed, Genova 1942, 10 m, UTM 33N, model AOI
```

```{figure} ../_static/bathymetry_AOI.png
:width: 100%

The bathymetry provided for the model area. Left: seabed elevation (m Genova 1942) with the
limits of the SDB detail and of the blend. Right: a cross-shore section in front of the GNSS
profiles, coloured by the source that dominates at each distance from shore.
```

## Step 1 – Sentinel-2 composite (Google Earth Engine)

Script: `scripts/gee/S2_composite_Lido_Jesolo.js`
(open <https://code.earthengine.google.com>, paste the script, *Run*).

What it does:

- selects all Sentinel-2 L2A images of June–September 2020–2026 over the Lido–Jesolo area
  (about 27 × 9 km, drawn in the script; larger than the model area);
- masks clouds with **Cloud Score+** and sun-glint/whitecaps pixel by pixel (SWIR band B11);
- discards whole images with too much glint (median B8 over water) or turbidity (median B5
  over water), or with less than 60% of the water visible;
- computes the **30th percentile** of each band, which favours the clearest days;
- exports a 12-band GeoTIFF (B1…B12), the number of valid observations per pixel, a CSV with
  the decision for every image, and the outline of the area as GeoJSON.

## Step 2 – ICESat-2 seabed photons (calibration data)

Notebook: `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` (runs on Google Colab; read it on this site:
{doc}`../notebooks/ATL24_Lido_Jesolo_SlideRule`).

**ICESat-2** is a NASA satellite carrying a green photon-counting lidar. Its official
bathymetry product **ATL24** classifies each photon as sea surface (class 41), seabed (class 40)
or other, and corrects the seabed heights for refraction. The notebook:

1. extracts all ATL24 photons inside the Lido–Jesolo area through the NASA **SlideRule** service
   (free; a GitHub login is required since November 2026);
2. keeps the seabed photons and converts their ellipsoidal heights to Genova 1942 with the
   same benchmark correction used for the GNSS profiles ({doc}`../fundamentals/vertical-datums`);
3. splits the data into **training** (70%) and **validation** (30%) **by track**, not by
   photon: neighbouring photons on the same track are almost identical, so splitting them
   would give an over-optimistic validation.

## Step 3 – Bathymetrix-AI

The Sentinel-2 composite and the ICESat-2 photons are fed to Bathymetrix-AI, which learns the
relation between seabed elevation and reflectance and applies it to every water pixel.

The result is useful only close to the shore. Compared with the ICESat-2 seabed points:

| Distance from shore | SDB minus ICESat-2 (median) |
|---|---|
| 0–100 m | +0.2 m |
| 100–700 m | +0.4 to +0.9 m (SDB too shallow) |
| 700–1500 m | +1.5 to +2.6 m: the SDB saturates at about −4 m |

In the turbid water of the northern Adriatic the light does not reach the seabed beyond a few
metres of depth, so the SDB cannot see the offshore slope. It still shows the **shape** of the
nearshore seabed (bars and troughs, alongshore changes), which ICESat-2, with its few tracks,
cannot resolve.

## Step 4 – Merge SDB, ICESat-2 and EMODnet

Script: `scripts/python/bathy_merge.py` (also in the shared folder `03_bathymetry/`, with the
input data and a README).

1. **Clean the ICESat-2 data.** Many ATL24 "seabed" photons over this coast are surface or
   water-column returns, especially on winter tracks with turbid water (seabed at −0.5 m two
   kilometres offshore). Only the **tracks that see a seabed deeper than 4 m between 1 and 4 km
   from shore** are kept (30 of 105 tracks over the sea); on those, the points shallower than
   −2.5 m more than 700 m from shore are discarded. Beyond 1.5 km from shore even these tracks no
   longer see the bottom, so ICESat-2 is used only within 1.5 km.
2. **Cross-shore profile.** A profile $h(d) = c - a\,d^m$ (similar to the equilibrium profile of
   Dean) is fitted to the clean points as a function of the distance $d$ from the shoreline.
3. **EMODnet offshore.** The EMODnet Digital Bathymetry (DTM 2024, about 115 m cells, mean sea
   level version) is a compilation of surveys. Compared with ICESat-2 between 400 and 1500 m from
   shore it is 0.54 m deeper, a datum offset that is removed. Beyond 1.5 km it keeps deepening
   (−10 m at about 2 km, −15 m at 3.5–4 km) where ICESat-2 flattens out at −5/−6 m: in the outer
   part of the model area the seabed comes from EMODnet only.
4. **Backbone.** The ICESat-2 profile within 700 m from shore, EMODnet beyond 1200 m, a linear
   blend in between.
5. **SDB detail near the shore.** Within 400 m of the shore the SDB is not used for its depth but
   for its **anomaly**: the SDB minus its own median at the same distance from shore. This keeps
   bars and troughs and removes the bias. Between 400 and 700 m the SDB detail fades out. West of
   x = 300 000 m, next to the Lido inlet jetty, the SDB comes from another Sentinel-2 tile with a
   different bias and is not used.
6. **ICESat-2 corrections offshore.** Beyond 400–700 m the backbone is corrected locally with the
   residuals of the nearby ICESat-2 points (Gaussian smoothing, 200 m, at most ±1.5 m). The
   corrections fade out between 1000 and 1500 m from shore, where ICESat-2 stops seeing the bottom.

**Check.** Built with the training tracks only and compared with the independent validation
tracks (within 1.5 km from shore), the merged bathymetry has a bias of +0.02 m and an RMSE of
**0.6 m** inside the model area (263 points). The SDB alone has a cross-validated RMSE of about
2.9 m. Just outside the model area, one validation track next to the Lido inlet jetty gives
depths 7 m larger than the bathymetry: a scour hole at the foot of the jetty, or noise. Beyond
1.5 km from shore there are no reliable ICESat-2 points to check EMODnet.

**Comparison with surveys.** In the merged bathymetry the −5 m isobath lies at a median 710 m from
shore (mean slope 0.0070), the −10 m isobath at 1.9 km and the −15 m isobath at 3.65 km. The 2004 surveys of the Consorzio Venezia Nuova, summarised by the
Province of Venice (2005), give slopes of 0.0052–0.0098 between 0 and −5 m along Cavallino. On the
adjacent Lido di Jesolo, Zunica (1990) reports gradients of 0.5–0.6% and the −10 m isobath about
2 km from the shore, consistent with EMODnet offshore.

The GeoTIFF has one band: the seabed elevation in m Genova 1942 (negative below the datum), with
no data (−9999) on land and outside the model area.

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
6. Open the **Tasks** tab and press **RUN** on each export (composite, valid-count, date table, area outline).

**ICESat-2 photons**

1. Open `notebooks/ATL24_Lido_Jesolo_SlideRule.ipynb` in Google Colab
   (*File → Upload notebook*).
2. *Runtime → Run all*. When SlideRule asks for it, log in with your GitHub account (the notebook
   prints a link and a code).
3. In section 2 the notebook counts the ATL24 granules in the area and in a larger box over the
   northern Adriatic: if there are none in the area, the tracks miss it or no seabed was
   detected.
4. The last cells save `…_training.csv` and `…_validation.csv`, download them or copy them to Drive.

**Merge**

Run Bathymetrix-AI on the composite and the photons, download the EMODnet DTM tile E5
(*ESRI ASCII Mean Sea Level*) from <https://emodnet.ec.europa.eu/en/bathymetry> and clip it to the
area, then (the inputs are in `03_bathymetry/inputs/`):

```bash
python scripts/python/bathy_merge.py --aoi AOI_model_Cavallino.geojson \
    --sdb SDB_BathymetrixAI_G42_UTM33_10m.tif --landwater LandWater_mask_S2_UTM33_10m.tif \
    --atl24 ATL24_fondale_Lido_Jesolo_training.csv ATL24_fondale_Lido_Jesolo_validation.csv \
    --emodnet EMODnet_E5_2024_MSL_Cavallino.asc --out bathy_AOI_G42_UTM33_10m.tif
```

Add `--fit-on training` to build it from the training tracks only and check it against the
validation tracks; remove `--emodnet` or add `--no-sdb` to see what each source adds.

## Limits you must discuss in your report

- **Optical depth limit.** Light must reach the seabed and come back. The northern Adriatic is
  turbid, especially near river mouths (Sile, Piave) and the lagoon inlets: the SDB sees only
  the first few metres and ICESat-2 the first 1.5 km.
- **Little alongshore detail offshore.** Beyond 700 m from shore the seabed comes from a
  profile, from EMODnet cells of about 115 m and from a few ICESat-2 tracks.
- **Datum of EMODnet.** It is moved to Genova 1942 with ICESat-2: an error in that offset
  (about ±0.3 m) shifts the whole offshore seabed.
- **Time mixing.** The Sentinel-2 composite mixes six summers and many tide levels, the
  ICESat-2 tracks span 2018–2026 and EMODnet compiles surveys of different years: the product is
  an average seabed, not the seabed on the day of your storm.
- **Sandbars and the inlet.** Mobile bars and the dredged Lido inlet channel change faster than
  any multi-year product can capture.
- **Resolution.** 10 m cells smooth out bars and troughs that matter for wave breaking.
- **The gap at the shoreline.** The bathymetry starts at the Sentinel-2 waterline, the LiDAR
  stops at the waterline of its own survey: fill the gap as explained in
  {doc}`../modelling/xbeach-qbeach`.

Carry an uncertainty of about **±0.6 m** within 1.5 km of the shore into your discussion of the
XBeach results. Farther offshore, where only EMODnet is available, it cannot be checked with
ICESat-2: assume about ±1 m.