# XBeach with QBeach: erosion and runup

```{admonition} At a glance
:class: note
**Steps 13 and 15** · Level 3 · QBeach (QGIS plugin) and XBeach

**You need:** `topobathy_AOI_G42_UTM33_5m.tif` and `forcing_event_G42.csv`

**You get:** the XBeach run: erosion, volumes, runup, to compare with the empirical runup
```

[XBeach](https://oss.deltares.nl/web/xbeach) is a process-based model of nearshore
hydrodynamics and morphodynamics during storms. [QBeach](https://qbeach.readthedocs.io/en/latest/)
is a QGIS plugin that builds XBeach models "pointy-clicky" from layers on the map. Installation
is described in {doc}`../getting-started/software`. Read the QBeach user guide before the session;
this page only tells you what to feed it for our site:

- BathyBuilder (grid and bed levels): <https://qbeach.readthedocs.io/en/latest/userguide/bathybuilder.html>
- ModelMaker (parameters, tide and waves): <https://qbeach.readthedocs.io/en/latest/userguide/modelmaker.html>
- ResultsWrangler (inspect the output): <https://qbeach.readthedocs.io/en/latest/userguide/resultswrangler.html>
- Launch XBeach: <https://qbeach.readthedocs.io/en/latest/runamodel/launchxbeach.html>

## 1. Build one elevation surface (Genova 1942, UTM 33N)

XBeach needs a single surface from the dunes to the offshore boundary, in the **same height
system** as the water levels (Genova 1942). Build it by merging the LiDAR DTM with the bathymetry
of the model area, as explained step by step, with examples, in {doc}`topobathy-merge`
(notebook 03, QGIS or `scripts/python/merge_dem.py`). The result is `topobathy_AOI_G42_UTM33_5m.tif`.

The GNSS profiles are **not** used to build the surface: they are used for the empirical runup
({doc}`runup`) and as an independent check of the model topography.

## 2. Draw the grid (BathyBuilder)

- Work in UTM 33N (EPSG:32633).
- The grid origin is **offshore**; *x* increases onshore. Rotate the grid so that *x* is
  perpendicular to the coastline and runs along your profiles: the long sides of the AOI already
  have that direction (onshore = towards 316.5°, alongshore = 46.5°).
- The grid must lie **inside the model area** (`04_AOI/AOI_model_Cavallino.geojson`), the area of
  the merged surface.
- Put the offshore boundary near the seaward edge of the AOI (about 4 km from the shoreline,
  where the seabed is at −15 to −16 m Genova 1942): it is where the waves enter the model. Rule of
  thumb: the depth there should be more than 2 × the peak $H_s$ of your storm, so that the waves are
  not yet breaking at the boundary. If your grid is shorter, read its offshore depth on the
  bathymetry and say in your report whether the rule is satisfied.
- Keep it small: a few hundred metres alongshore around your profiles and a resolution of a few
  metres cross-shore (finer on the beach) keeps run times reasonable.

Export `bed.dep`, `x.grd`, `y.grd`.

## 3. Forcing and parameters (ModelMaker)

- Load your forcing CSV (`forcing_event_G42.csv` from notebook 02, or the output of `water_levels.py`) as a table layer in QGIS, with correct field
  types (date-time and decimals, not strings).
- Map the fields: tide level = **water level in Genova 1942**, wave height = `Hs_m`,
  period = `Tp_s`, direction = `dir_from_deg`. Use the same tide for both offshore corners.
- Start with the default spreading and peak enhancement.
- Simulation duration: the length of your event window, in seconds.
- Outputs: at least the water level `zs`, the bed level `zb` and the wave height `H`;
  add the time-averaged and maximum water level if available.

Run a short test (e.g. 1 hour) before the full event.

## 4. Run and analyse (ResultsWrangler)

Run XBeach as explained in *Launch XBeach* of the QBeach docs, then:

- **Erosion**: map and profile the difference $z_b(\text{end}) - z_b(\text{start})$; compute the
  eroded volume per metre of beach above a reference level (for example 0 m Genova 1942), and
  the retreat of the dune foot and of the shoreline.
- **Runup**: from the time series of `zs` and `zb` along your profile, find the most landward
  wet cell (water depth > a few centimetres) at each output time; its elevation is the runup
  elevation. Compare its maximum with the $R_{2\%}$ from the empirical models ({doc}`runup`).

## Things that will go wrong (and are worth discussing)

- Elevations and water levels in different datums → flooding of the whole domain, or no water.
- Waves coming from the wrong side → check the direction convention in `params.txt` / `jonswap.txt`.
- Too coarse a grid at the shoreline → unrealistic runup.
- XBeach parameters for morphology (sediment size, `morfac`, …) left at default without
  thinking: say what they are and why you kept them.
