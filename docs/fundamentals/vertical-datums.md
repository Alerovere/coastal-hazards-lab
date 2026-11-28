# Vertical datums: from the ellipsoid to Genova 1942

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
3. Apply $H = h - N$ to every point of your group's profiles.
4. Compute also the heights above ZMPS: $H_{ZMPS} = H_{G42} + 0.2356$.
5. Estimate the uncertainty of your heights. Consider at least:
   - the RTK precision (`Elevation RMS`) and the scatter of the benchmark measurements;
   - the distance between the benchmark and the beach (about 9 km): *N* is not constant;
   - the age of the IGM height (2005) and the subsidence of Venice (order of 1 mm/yr);
   - the base station: all profiles of 5 May share the same base, so any error in its
     position shifts all points by the same amount.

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
