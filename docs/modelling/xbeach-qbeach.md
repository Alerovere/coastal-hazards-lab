# XBeach with QBeach: erosion and runup

[XBeach](https://oss.deltares.nl/web/xbeach) is a process-based model of nearshore
hydrodynamics and morphodynamics during storms. [QBeach](https://qbeach.readthedocs.io/en/latest/)
is a QGIS plugin that builds XBeach models "pointy-clicky" from layers on the map. Read the
QBeach user guide before the session; this page tells you what to feed it for our site.

## 1. Build one elevation surface (Genova 1942, UTM 33N)

XBeach needs a single grid of bed elevations covering the dunes, the beach and the nearshore
seabed, all in the **same vertical datum** as the water levels. Combine, in this order of
priority:

1. your **GNSS profiles** (beach, May 2026) – the most recent and most accurate data;
2. the **LiDAR DTM** (dunes and back-barrier) – {doc}`../data/lidar`;
3. the **satellite-derived bathymetry** (seabed) – {doc}`../data/bathymetry`.

A practical way in QGIS:

- interpolate the GNSS points of your profiles into a narrow raster strip
  (*Processing → Interpolation → TIN interpolation*, 2 m cells);
- merge the three rasters with *Raster → Miscellaneous → Merge*, listing the GNSS raster first
  so that it wins where layers overlap (or use `scripts/python/merge_dem.py`);
- check the junctions: steps of tens of centimetres between LiDAR and bathymetry around the
  waterline are common. Smooth them, and report it.

Keep the convention **positive up**: land above 0, seabed negative. Do not convert to depths.

## 2. Draw the grid (BathyBuilder)

- Work in UTM 33N (EPSG:32633).
- The grid origin is **offshore**; *x* increases onshore. Rotate the grid so that *x* is
  perpendicular to the coastline and runs along your profiles.
- The offshore boundary should be at the depth of the wave data point if possible, and at least
  where waves are not yet breaking during the storm (rule of thumb: depth > 2 × the peak $H_s$).
- Keep it small: a few hundred metres alongshore and a resolution of a few metres cross-shore
  (finer on the beach) keeps run times reasonable.

Export `bed.dep`, `x.grd`, `y.grd`.

## 3. Forcing and parameters (ModelMaker)

- Load your forcing CSV (from `water_levels.py`) as a table layer in QGIS, with correct field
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
