# Inundation maps in QGIS (`r.lake`)

```{admonition} At a glance
:class: note
**Step 8** (Level 1, the storm today) and **Step 12** (Level 2, future sea level) · QGIS `r.lake`

**You need:** `dtm_AOI_G42_UTM33_2m.tif`, `qgis_profiles_TWL.csv`, `rlake_levels_today.csv` (Level 2: `rlake_levels_SLR.csv`)

**You get:** the flooded-area rasters and the maps for the report
```

The runup analysis ({doc}`runup`) gives you the maximum total water level (TWL) of your storm on
each GNSS profile. A profile is a line: to show **which part of the beach, of the dunes and of the
area behind them is reached by the water**, you extend that level over the LiDAR DTM inside the
model area (AOI) with the GRASS tool **`r.lake`** in QGIS.

## How `r.lake` works

`r.lake` fills a terrain with water up to a given **water level**, starting from a **seed point**:
a cell is flooded if it is lower than the water level **and** connected to the seed through other
flooded cells. A hollow behind a dune that is not overtopped stays dry. The output is a raster of
**water depth** (water level − ground), empty where the ground is dry.

This is a *static* ("bathtub" with connectivity) map: it assumes the maximum TWL is reached
everywhere the ground is lower and connected to the beach. It ignores how long the water stays
and how much water overtops the dune, so behind an overtopped dune it **overestimates** the
flooded area. Level 3 (XBeach) is the process-based alternative.

## What you need

| Input | From |
|---|---|
| QGIS with the **GRASS** provider (check that `r.lake` appears in the Processing Toolbox) | {doc}`../getting-started/software` |
| The model area `04_AOI/AOI_model_Cavallino.geojson` | base data, {doc}`../getting-started/base-data` |
| The LiDAR DTM of the AOI, in UTM 33N, 2 m, Genova 1942 (`dtm_AOI_G42_UTM33_2m.tif`) | {doc}`../data/lidar` |
| `qgis_profiles_TWL.csv`, `rlake_levels_today.csv` (and `rlake_levels_SLR.csv` for Level 2) | notebook 02, folder `runup_<group>/` |

The two CSV files from notebook 02 contain:

- `qgis_profiles_TWL.csv`: one row per profile, with a **seed point** (`x_seed`, `y_seed`, UTM 33N),
  the GNSS point of the profile closest to 1.5 m Genova 1942 (dry beach, inside the LiDAR
  coverage), and the maximum TWL of the lowest, median and highest runup model;
- `rlake_levels_today.csv`: the three **water levels** to use today (lowest, median and highest
  model, each the median across your profiles) and how much they vary between profiles;
- `rlake_levels_SLR.csv` (Level 2): the water levels for each scenario and target year, for the
  17th, 50th and 83rd percentile of the sea-level projections (median runup model).

## Step by step

1. **Project.** Open a new QGIS project and set its CRS to **EPSG:32633** (WGS 84 / UTM zone 33N).
2. **AOI.** Add `AOI_model_Cavallino.geojson`. All inundation maps (and the XBeach model) are
   computed inside this rectangle, aligned with the coast ({doc}`../getting-started/overview`).
3. **DTM.** Add the DTM prepared as explained in {doc}`../data/lidar` (merged, reprojected to
   EPSG:32633 at 2 m and clipped to the AOI), `dtm_AOI_G42_UTM33_2m.tif`. Check that it covers
   the beach, the dunes and the area behind them in the whole AOI.
4. **Seed points.** *Layer → Add Layer → Add Delimited Text Layer*: choose
   `qgis_profiles_TWL.csv`, *Point coordinates* with X = `x_seed`, Y = `y_seed`, CRS EPSG:32633.
   Open `rlake_levels_today.csv` the same way, with *No geometry*, to read the water levels.
5. **Run `r.lake`.** *Processing → Toolbox*, search **r.lake** (GRASS) and set:
   - *Elevation*: your DTM;
   - *Water level*: the median-model level of `rlake_levels_today.csv`;
   - *Seed point coordinates*: click the `…` button and click on one of the seed points on the map
     (or type it, e.g. `300869.0,5034911.2 [EPSG:32633]`);
   - *Advanced parameters → GRASS GIS region extent*: calculate from the **AOI layer**;
     *region cellsize*: **2**;
   - *Lake*: save to a file, e.g. `lake_today_median.tif`.

   The GRASS region is a rectangle aligned with north (the bounding box of the AOI): cut the
   result to the rotated AOI with *Raster → Extraction → Clip Raster by Mask Layer*, mask = AOI.
6. **Repeat** for the lowest-model and highest-model levels. Instead of running the tool three
   times, right-click `r.lake` in the toolbox and choose *Execute as Batch Process*: one row per
   water level.
7. **Check the result.** If the output is empty, the seed point is on a cell without LiDAR data or
   higher than the water level: move it to another seed point. Compare the extent with what you
   expect from the impact regime of your profiles: if the regime is *collision*, the water should
   reach the dune foot but not cross the crest.

```{tip}
If notebook 02 warns that the TWL differs by more than 0.2 m between your profiles, run `r.lake`
once per profile, each with its own seed point and water level, and discuss the differences.
```

## Map the uncertainty

Style the three lakes as single-colour layers (*Symbology → Singleband pseudocolor* with one
class, or *Paletted/Unique values*) and stack them: highest model at the bottom (lightest colour),
median in the middle, lowest model on top (darkest colour). The dark area is reached by the water
whatever runup model you trust; the light area only by the most pessimistic one.

**Flooded area.** For each lake, *Raster → Raster Calculator* with `"lake_today_median@1" > 0`
gives a 1/0 raster; *Processing → Raster layer unique values report* on it gives the area of
the value 1 in m². Alternatively *Raster → Conversion → Polygonize* and `$area` in the field
calculator.

**Print layout.** *Project → New Print Layout*: map, legend, scale bar, north arrow, and a
note with the CRS (EPSG:32633), the height system (**Genova 1942**), the LiDAR product year
and the event. Export it as PDF or PNG for the report.

## Level 2 – Future inundation maps

Run `r.lake` (batch mode) with the water levels of `rlake_levels_SLR.csv`, at least for two
scenarios and two target years. For each case map the 17th, 50th and 83rd percentile as above
(dark = 17th, light = 83rd): the map now shows the uncertainty of the sea-level projections.
Compute the flooded area of each case and compare it with today.

## LiDAR versus GNSS

The map is drawn on the LiDAR surface, which is older than the GNSS profiles of May 2026. On the
2026 profiles the beach is a few decimetres **higher** than in the LiDAR (accretion), while
hard surfaces agree within about 10 cm (Exercise 2 of {doc}`../fundamentals/vertical-datums`).
A beach that is higher today means the map **overestimates** the flooded area on the beach.

## Questions for your report

- Which parts of the beach, of the dune and of the area behind it are reached by the water?
  Where is the dune overtopped, and what happens behind it?
- How large is the difference between the lowest and the highest runup model on the map?
- Is your map conservative, given the difference between LiDAR and GNSS?
- The water level comes from a few profiles: how representative is it of the whole AOI?
- (Level 2) From which scenario and year does the water reach areas that are dry today? How does
  the uncertainty of the projections compare with the spread of the runup models?
