# Vertical datums: from the ellipsoid to Genova 1942

```{admonition} At a glance
:class: note
**Step 2** · Level 1 · Excel or Python

**You need:** `01_GNSS_profiles/` and `02_benchmark/` from the base data

**You get:** your value of *N* and one `Gxx_G42.csv` per dataset, with columns `profile, x, y, dist_m, H_G42`
```

## Three kinds of height

**Ellipsoidal height (*h*).** GNSS receivers measure positions relative to a mathematical
surface, the reference ellipsoid (GRS80, practically identical to WGS84). The ellipsoid has
nothing to do with the sea: in Venice it lies about 43 m *below* mean sea level.

**Orthometric height (*H*).** Height above the **geoid**, the equipotential surface of the
Earth's gravity field that best fits mean sea level. In practice each country fixes its own
zero with a tide gauge. In Italy the national height system is **Genova 1942**: the zero is
the mean sea level measured at the Genova tide gauge, carried across the country by
geometric levelling through thousands of benchmarks maintained by the *Istituto Geografico
Militare* (IGM).

**Geoid undulation (*N*).** The separation between the two surfaces:

$$
H = h - N
$$

*N* changes from place to place. In Italy it is provided by the IGM geoid model
**ITALGEO2005**. In this lab we will instead **measure** *N* directly on a benchmark of known
height, which is the most accurate approach close to the benchmark.

## Local water-level datums in Venice

Venice also has its own historical zero: the **Zero Mareografico di Punta della Salute 1897
(ZMPS)**, defined as the mean sea level at Punta della Salute over a 25-year period around
1897. All water levels published for the Venice lagoon (tide gauges, *acqua alta* forecasts)
refer to ZMPS. The ZMPS lies about **0.24 m below** the Genova 1942 zero.

Because of subsidence and sea-level rise, the present-day mean sea level in Venice is about
30 cm above ZMPS, i.e. a few cm above the Genova 1942 zero. Keep in mind that *"zero"* never
means *"present sea level"*.

## The benchmark at Punta della Salute

The IGM levelling benchmark **0170#_D01_003#** (Punta della Dogana, tide-gauge connection),
point **C1 (CSO, bolt)**, has the following official heights (IGM, levelled in 2005):

| Quantity | Value |
|---|---|
| Height of C1 in Genova 1942 | **1.3668 m** |
| Difference Genova 1942 – ZMPS | **0.2356 m** (the ZMPS zero is lower) |
| Height of C1 above ZMPS | 1.3668 + 0.2356 = **1.6024 m** |

```{figure} ../_static/benchmark_figure.png
:width: 90%

Ellipsoid, Genova 1942 and ZMPS at the IGM benchmark of Punta della Salute
(not to scale). The value shown for the ellipsoidal height is indicative: compute your own
from the measurements in the shared folder.
```

## Exercise 1 – Convert the GNSS profiles to Genova 1942

1. Open `02_benchmark/benchmark_PuntaSalute_GNSS.csv`. Compute the ellipsoidal height of the
   benchmark from the seven measurements. Mean or median? Look at the spread of the values
   and at the `Tilt angle` column, and justify your choice.
2. Compute the local geoid undulation $N = h_{C1} - H_{C1}$.
3. Apply $H = h - N$ to every point of the profiles you use (all groups can use all the datasets G01–G06).
4. Compute also the heights above ZMPS: $H_{ZMPS} = H_{G42} + 0.2356$.
5. Estimate the uncertainty of your heights. Consider at least:
   - the RTK precision (`Elevation RMS`) and the scatter of the benchmark measurements;
   - the distance between the benchmark and the beach (about 9 km): *N* is not constant;
   - the age of the IGM height (2005) and the subsidence of Venice (order of 1 mm/yr);
   - the base station: all profiles of 5 May share the same base, so any error in its
     position shifts all points by the same amount.

### Doing it in Excel (or any spreadsheet)

Excel is perfectly adequate for this exercise; LibreOffice Calc and Google Sheets work the same way.

1. **Import the CSV correctly.** The files use the comma as column separator and the dot as
   decimal separator. With Italian (or other European) regional settings, double-clicking the file
   often merges the columns or turns `43.412` into a wrong number. Use instead
   *Data → From Text/CSV*, choose *Delimiter: Comma* and, under the locale/file origin option,
   *English (United States)*; or open the file in Google Sheets with *File → Import*.
2. **Benchmark.** In the benchmark sheet compute `=AVERAGE(...)`, `=MEDIAN(...)` and `=STDEV.S(...)`
   of the `Ellipsoidal height` column, then $N$ in a separate cell
   (for example `=B10-1.3668`).
3. **Profiles.** In each profile file you use, add a column `H_G42` with
   `=[Ellipsoidal height cell] - $N$cell` (use an absolute reference such as `$B$10` for $N$),
   and a column `H_ZMPS` with `= H_G42 + 0.2356`.
4. **Plot** each profile: elevation (`H_G42`) against point number, or against the distance from
   the first point (see the tip below).

### Doing it in Python

If you are comfortable with Python, the same steps take a few lines with `pandas`:

```python
import numpy as np
import pandas as pd
from pyproj import Transformer

bm = pd.read_csv("02_benchmark/benchmark_PuntaSalute_GNSS.csv")
h_c1 = bm["Ellipsoidal height"].median()   # or .mean(): justify your choice
print(bm["Ellipsoidal height"].describe())

H_C1 = 1.3668                              # IGM height of C1, Genova 1942 (m)
N = h_c1 - H_C1                            # local geoid undulation

p = pd.read_csv("01_GNSS_profiles/G04_2026-05-05_GNSS_RTK.csv")
p["H_G42"] = p["Ellipsoidal height"] - N
p["H_ZMPS"] = p["H_G42"] + 0.2356

# profile number from the point name, e.g. "transetto 2 p14" -> 2
p["profile"] = p["Name"].str.extract(r"(\d+)\D+\d+\s*$")[0]

# cross-shore distance from the lowest (most seaward) point of each profile, in metres
to_utm = Transformer.from_crs(4326, 32633, always_xy=True)
p["x"], p["y"] = to_utm.transform(p["Longitude"].values, p["Latitude"].values)
p = p.dropna(subset=["profile"])          # points that do not belong to a profile
first = p.loc[p.groupby("profile")["H_G42"].idxmin(), ["profile", "x", "y"]].set_index("profile")
p["dist_m"] = np.hypot(p["x"] - p["profile"].map(first["x"]),
                       p["y"] - p["profile"].map(first["y"]))

p[["profile", "Name", "x", "y", "dist_m", "H_G42", "H_ZMPS"]].round(3).to_csv("G04_G42.csv", index=False)
```

The output file is already in the format required by notebooks 02 and 03 ({doc}`../modelling/runup`,
{doc}`../modelling/inundation-maps`): `profile, x, y, dist_m, H_G42` (`x`, `y` in UTM 33N, needed for
the inundation map).
Check the regular expression on your own point names: the survey teams did not all name their points in the same way.

```{tip}
The distance along the profile is needed for the runup analysis. In Excel you can get it by
loading the CSV in QGIS, reprojecting the points to UTM 33N (EPSG:32633), adding `$x` and `$y`
with the field calculator, and computing the distance from the **most seaward (lowest) point**
of each profile with `=SQRT((x-x0)^2+(y-y0)^2)`, so that the distance increases landward, as
the notebooks expect. Keep the two coordinate columns and name them `x` and `y`: the
inundation map needs them. Save the sheet as CSV with the columns `profile, x, y, dist_m, H_G42`
(comma separator, dot as decimal separator).
```

```{admonition} Check your result
:class: tip
After conversion, the lowest points of the profiles (near the waterline) should be close to
present mean sea level, i.e. within a few decimetres of 0 m Genova 1942. If you get values
around 43 m or −0.24 m, you have skipped a step or applied a correction with the wrong sign.
```

## Exercise 2 – Check your profiles against the LiDAR

After downloading the LiDAR DTM ({doc}`../data/lidar`), sample it at your GNSS points and
compute the difference $H_{GNSS} - H_{LiDAR}$.

- On **stable, hard surfaces** (wooden walkways, paths, parking) the difference tells you how
  well the two datasets share the same vertical datum.
- On the **beach and dunes** the difference also contains the real morphological change
  between the LiDAR survey and May 2026. Map it: where has the beach gained or lost sand?

## Coordinate reference systems used in the lab

| Data | Horizontal CRS |
|---|---|
| GNSS profiles, AOI | geographic ETRF2000 / WGS84 (EPSG:4326) |
| LiDAR tiles (as downloaded) | geographic WGS84 (EPSG:4326), 2 m cells |
| Bathymetry, XBeach model | WGS 84 / UTM zone 33N (EPSG:32633) |

Reproject everything to **UTM 33N** before building the XBeach grid: QBeach works in metres.
The differences between ETRF2000 and WGS84 (well below 1 m) are negligible at the
resolution of this exercise.
