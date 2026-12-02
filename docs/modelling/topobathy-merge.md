# Merging LiDAR and bathymetry (topo-bathymetry)

```{admonition} At a glance
:class: note
**Step 14** · Level 3 · notebook 03 (Colab) or QGIS

**You need:** the four LiDAR tiles, `bathy_AOI_G42_UTM33_10m.tif`, the AOI

**You get:** `topobathy_AOI_G42_UTM33_5m.tif`, the surface on which XBeach runs
```

XBeach needs **one** surface that goes from the dunes down to the offshore boundary of the model.
No single dataset does that: the LiDAR stops at the waterline, the bathymetry starts there. In
this tutorial you join them into one raster, the **topo-bathymetry** of the model area.

```{figure} ../_static/merge_topobathy.png
:width: 100%

The merge in the model area. (a) The merged surface at 5 m (m Genova 1942) with the AOI (black)
and a cross-shore line (magenta). (b) Zoom on the shoreline (red box in a): brown cells come
from the LiDAR, blue cells from the bathymetry, red cells were empty and have been interpolated.
(c) The surface along the magenta line: the LiDAR ends at +0.25 m, the bathymetry starts at
−0.36 m, 40 m farther seaward; the gap is bridged by interpolation.
```

## What you start from

| | LiDAR DTM | Bathymetry |
|---|---|---|
| What it measures | the ground (beach, dunes, back-barrier) | the seabed |
| Where | land and dry beach only: no returns from water and wet sand | sea only: no data on land |
| Cell size | 2 m | 10 m |
| Height system | Genova 1942 (geoid ITALGEO2005) | Genova 1942 |
| Coordinates | WGS 84 geographic (EPSG:4326), as downloaded | UTM 33N (EPSG:32633) |
| File | 4 tiles: `veneto_140_C45421242`, `…C45421244`, `…C45441244`, `…C45441246` (`_0202_DTM.tiff`) – {doc}`../data/lidar` | `03_bathymetry/bathy_AOI_G42_UTM33_10m.tif` – {doc}`../data/bathymetry` |
| No data | −9999 | −9999 |

The goal: a raster in **UTM 33N**, **Genova 1942**, **positive up** (land above 0, seabed below 0),
covering the whole model area (`04_AOI/AOI_model_Cavallino.geojson`) with no holes.

## Three rules before you start

**1. Both surfaces must be in the same height system.** Here both are already in Genova 1942: do
not apply any vertical correction. Mixing systems is the most common mistake, and it is not
small.

```{admonition} Example – what a datum error does to the shoreline
:class: tip
The beach face of Cavallino has a slope of about 0.015 (1.5 m every 100 m). An error of
0.5 m in the height of the bathymetry moves the waterline of your model by
0.5 / 0.015 ≈ **33 m**. If you had used EMODnet with its own zero (mean sea level, 0.54 m below
our Genova 1942 surface here) the whole seabed would be 0.54 m too deep; if you had used the
ZMPS zero of the Venice tide gauge it would be 0.24 m off. Always check the height system of
every file you put into the model.
```

**2. Positive up.** We store **elevations**, not depths: a seabed 5 m below the datum is
**−5 m**, not +5 m. If a tool asks for depths, change the sign only at the very end, and only if
that tool requires it.

**3. No data is not a height.** Cells without data contain −9999. If a tool reads them as real
values you get a 9999 m deep hole. When you open a raster in QGIS, *Layer Properties →
Information* shows the no-data value: it must be −9999 for both files. If the minimum of a layer
is −9999, the no-data value is not set.

## Why there is a gap at the shoreline

Look at panel (c) of the figure. The LiDAR stops at about +0.25 m: the laser does not come back
from wet sand and water. The bathymetry starts at about −0.36 m: it begins at the waterline of
the Sentinel-2 images. Between the two there is a strip without data, the swash zone, which is
exactly where waves run up during a storm.

```{admonition} Example in numbers
:class: tip
Along the magenta line of the figure (5 m cells):

| | distance from the landward edge of the AOI | elevation |
|---|---|---|
| last LiDAR cell | 645 m | +0.25 m |
| first bathymetry cell | 685 m | −0.36 m |
| gap | 40 m (7 cells) | 0.61 m of height |

The interpolated slope across the gap is 0.61 / 40 ≈ **0.015**, a realistic beach-face slope
(compare it with the slope β of your GNSS profiles in notebook 02). Over the whole AOI the gap
covers about 10.8 ha: along 3 km of coast that is an average width of about 35 m.
```

The two datasets were also measured in different years: the LiDAR is older than the GNSS profiles
of 2026, the bathymetry is an average of 2018–2026. Small steps at the junction are therefore
normal; steps larger than about 30 cm are not, and usually mean a datum or no-data mistake.

## Choose the cell size

The LiDAR has 2 m cells, the bathymetry 10 m. The merged surface does not need to be finer than
the grid of your XBeach model, which will be a few metres cross-shore near the beach and coarser
offshore. **5 m** is a good compromise:

| Cell size | Cells over the AOI (3.0 × 5.2 km) | File size (approx.) | Comment |
|---|---|---|---|
| 2 m | 3.9 million | 15 MB | keeps every LiDAR detail; slow to handle |
| **5 m** | **0.6 million** | **2.5 MB** | dunes and beach still well resolved |
| 10 m | 0.16 million | 0.6 MB | dune crests become smoother and lower |

When you go from 2 m to 5 m, use the **average** of the LiDAR cells (resampling *Average*): the
average keeps the right volume of sand. For the bathymetry, from 10 m to 5 m, use **bilinear**
interpolation: it gives a smooth seabed.

## Option A – in QGIS, step by step

Set the project CRS to **EPSG:32633** and load `AOI_model_Cavallino.geojson`.

**Step 1 – LiDAR on the 5 m grid.** Merge the four tiles (*Raster → Miscellaneous → Merge*, no
data −9999, see {doc}`../data/lidar`). Then *Raster → Projections → Warp (Reproject)*:

- target CRS: EPSG:32633;
- *Resampling method*: **Average**;
- *Output file resolution in target georeferenced units*: **5**;
- *Georeferenced extents of output file*: calculate from the **AOI layer**;
- no data −9999; save as `lidar_AOI_5m.tif`.

**Step 2 – bathymetry on exactly the same grid.** Again *Warp (Reproject)*, on
`bathy_AOI_G42_UTM33_10m.tif`:

- *Resampling method*: **Bilinear**;
- resolution **5**;
- *Georeferenced extents*: calculate from **`lidar_AOI_5m.tif`** (not from the AOI): this way the
  two rasters have the same origin and the same cells;
- save as `bathy_AOI_5m.tif`.

```{admonition} Check that the grids are aligned
:class: tip
Open *Layer Properties → Information* for both rasters: *Extent*, *Width*, *Height* and
*Pixel size* must be identical. If the origin differs by half a cell (for example 298947.5 instead
of 298950), the merge mixes cells that are 2.5 m apart and you get a saw-tooth shoreline.
*Raster → Align Rasters* does the same job for several rasters at once.
```

**Step 3 – merge.** *Raster → Miscellaneous → Merge*:

- input layers, **in this order**: first `bathy_AOI_5m.tif`, then `lidar_AOI_5m.tif`. Where both
  have data, the **last** layer wins: we want the LiDAR on land;
- *Input pixel value to treat as no data*: **−9999**; *Assign specified no-data value to
  output*: **−9999**;
- save as `merged_AOI_5m.tif`.

Check it with the *Identify* tool: a cell on the dune gives a LiDAR value (for example +3.5 m), a
cell at sea a bathymetry value (−4 m, −10 m…), a cell on the wet beach has no data: that is the
gap.

**Step 4 – fill the gap.** *Raster → Analysis → Fill NoData*:

- *Maximum distance (in pixels) to search out for values to interpolate*: **60**. The distance is in
  **cells**, not metres: with 5 m cells, 60 cells = 300 m, much more than the 35–60 m gap; with
  2 m cells you would need 150;
- *Number of smoothing iterations*: **0** (or 1 for a slightly smoother junction);
- save as `merged_filled_AOI_5m.tif`.

**Step 5 – cut to the AOI.** *Fill NoData* also fills the empty corners outside the AOI.
Remove them with *Raster → Extraction → Clip Raster by Mask Layer*, mask = AOI, no data −9999.
Save as `topobathy_AOI_G42_UTM33_5m.tif`. This is the surface for QBeach.

**Step 6 – look at the junction.** Open *View → Elevation Profile* (QGIS 3.26 or later), add
the merged surface, draw a line across the beach and compare with panel (c) of the figure. Repeat
in two or three places along the coast.

## Option B – with notebook 03 in Google Colab (recommended)

[**Open notebook 03 – Merging LiDAR and bathymetry in Colab**](https://colab.research.google.com/github/Alerovere/coastal-hazards-lab/blob/main/notebooks/03_merge_LiDAR_bathymetry.ipynb)
(`notebooks/03_merge_LiDAR_bathymetry.ipynb`; you can also read it on this site:
{doc}`../notebooks/03_merge_LiDAR_bathymetry`)

Put in your Drive folder `coastal_lab` the AOI, the four LiDAR tiles **as downloaded** (no need to
merge or reproject them) and `bathy_AOI_G42_UTM33_10m.tif`. The notebook does the same steps as
QGIS, one cell per step, and after every step it shows a figure: the LiDAR on the grid, the
bathymetry, a map of where each value comes from with the gap in red, the filled surface, a
cross-shore section and a zoom on the junction. If your profiles `Gxx_G42.csv` (with `x`, `y`) are in
the folder, it also compares the merged surface with your GNSS points.

```{admonition} Example – the comparison with the GNSS profiles (course data, G01 and G04)
:class: tip
| Where the merged surface comes from | GNSS points | GNSS − merged (median) |
|---|---|---|
| LiDAR (dry beach, dunes) | 385 | +0.46 m |
| interpolated (the gap) | 35 | +0.69 m |
| bathymetry | 8 | +0.71 m |

The beach of 2026 is about half a metre higher than in the older LiDAR, and even more in the swash
zone: the model starts from a lower beach than the one measured with GNSS in May 2026. How would this
change the erosion and the runup computed by XBeach?
```

## Option C – with the Python script

`scripts/python/merge_dem.py` does the same steps as the notebook in one command:

```bash
python merge_dem.py --aoi AOI_model_Cavallino.geojson \
    --lidar veneto_140_C45421242_0202_DTM.tiff veneto_140_C45421244_0202_DTM.tiff \
            veneto_140_C45441244_0202_DTM.tiff veneto_140_C45441246_0202_DTM.tiff \
    --bathy bathy_AOI_G42_UTM33_10m.tif --res 5 --out topobathy_AOI_G42_UTM33_5m
```

In Google Colab: upload the files, run `!pip install rasterio` and then the same command with
`!python` in front.

The script tells you what it does. With the data of the course it prints:

```text
Grid: 1148 x 1164 cells of 5 m, 620457 inside the AOI
LiDAR:         85562 cells,  -2.49 to  6.54 m
Bathymetry:   530769 cells, -16.12 to  0.00 m
Overlap:         176 cells, LiDAR - bathymetry median +0.79 m (the LiDAR is kept)
Empty cells inside the AOI before filling: 4302 (10.8 ha)
Interpolated: 4302 cells; still empty: 0 (increase --max-gap if they are inside the model area)
Saved topobathy_AOI_G42_UTM33_5m.tif
Saved topobathy_AOI_G42_UTM33_5m_section.png
```

How to read it:

- **Grid** – the bounding box of the AOI is 1148 × 1164 cells, but only 620 457 are inside the
  (rotated) AOI; the others are no data.
- **LiDAR** – only 14% of the AOI is land. The lowest values (about −2.5 m) are probably ditches
  or canals behind the dunes, the highest (6.5 m) the top of the dunes.
- **Bathymetry** – from −16.1 m at the offshore edge to 0 m at the waterline.
- **Overlap** – in 176 cells (0.4 ha) both datasets have a value, because the Sentinel-2
  waterline and the LiDAR waterline are not in the same place. There the LiDAR is 0.79 m higher:
  it is the dry beach, and the LiDAR is kept.
- **Empty cells** – the gap (10.8 ha), filled completely. If some cells stay empty, increase
  `--max-gap` (in metres).

Options: `--res` (cell size), `--max-gap` (largest distance bridged by interpolation, default
300 m), `--smooth` (smoothing of the junction, in cells; 0 = none), `--source` (also writes a
raster that says where every value comes from: 1 LiDAR, 2 bathymetry, 3 interpolated).

## Check your surface

1. **Range of values.** Expect about −16 m (offshore edge) to +7 m (dunes). A minimum of −9999
   means that the no-data value was lost along the way (rule 3).
2. **Hillshade.** *Raster → Analysis → Hillshade*: look for straight lines at the edges of the LiDAR
   tiles or of the Sentinel-2 images, and for steps along the shoreline.
3. **Against your GNSS profiles.** *Processing → Sample raster values* with your GNSS points
   (Genova 1942). On hard surfaces (paths, the deck of the beach bar) the difference should be
   within 10 cm; on the beach the GNSS of 2026 is higher than the LiDAR by about 0.5 m (median
   +0.48 m for G04): the beach has accreted since the LiDAR survey. Your model starts from the
   **older**, lower beach: say it in your report.
4. **Offshore.** Far from the shore the merged surface must be identical to the bathymetry: the
   merge only changes the land and the gap.

## Common mistakes

| What you see | Probable cause | Fix |
|---|---|---|
| a step of 0.5–1 m all along the shoreline | the two rasters are in different height systems | check both: both must be Genova 1942 |
| a hole of −9999 m | no-data value not set, read as a height | set no data = −9999 in every step |
| a saw-tooth shoreline, stripes | the two grids are not aligned | step 2: extent from the LiDAR raster, same cell size |
| the sea is on land and the land is under water | elevations turned into depths (sign) | keep positive up |
| the gap is still empty after Fill NoData | maximum distance given in metres instead of cells | 60 cells at 5 m (150 at 2 m) |
| corners outside the AOI have values | Fill NoData extrapolates outwards | step 5: clip by the AOI |
| everything is 10 times too coarse | the merge was done on the 10 m grid of the bathymetry | resample to 5 m first (steps 1–2) |

## Questions for your report

- How wide is the gap on your profiles, and which slope does the interpolation give? How does it
  compare with the slope β measured on your GNSS profiles (notebook 02)?
- Where on the coast is the step between LiDAR and bathymetry largest? Why there?
- Repeat the merge with `--max-gap 20`: what remains empty, and why would XBeach not accept it?
- The LiDAR, the bathymetry and your storm come from different years. Which of the three dates
  does your model represent?

Next: build the XBeach grid on this surface – {doc}`xbeach-qbeach`.
