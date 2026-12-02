# The assignment

**Start here.** This page describes, in one place, what you have to do, what you have to hand in
and how your work will be graded. The other pages of this site are the tutorials you follow
along the way: you do not need to read them all, only the ones on the path you choose.

## The question

> *What did your storm do to the beach of Cavallino-Treporti, and what would the same storm do
> with the sea level of the future?*

Each group chooses **one real storm** that hit the Venetian coast after 1985 and reconstructs
how high the water reached on at least three **beach profiles** of Cavallino-Treporti, measured with GNSS-RTK in
May 2026 by the students of the 2025–2026 Master's degree field laboratory.
Depending on the mark you aim for, you then project the same storm into the future and/or
simulate the erosion of the beach with a numerical model.

## Three levels, three ceilings

The work is organised in three cumulative levels. Each level sets the **maximum** mark you can
get; the actual mark depends on how well the work at that level is done (see
[How the work is assessed](#how-the-work-is-assessed)).

| Level | What you do | Maximum mark |
|---|---|---|
| **1 – Runup and inundation map** (required) | Datum conversion of the profiles, waves and water level of your storm, empirical runup and total water level, storm impact regime on each profile, and the **map of the area reached by the water** on the LiDAR | **25/30** |
| **2 – + Sea-level rise** | Level 1, plus the same storm under IPCC AR6 sea-level projections for Venice (NASA Sea Level Projection Tool), at least two scenarios and two target years, with the **future inundation maps** | **27/30** |
| **3 – + XBeach** | Level 2, plus a process-based simulation of the storm with XBeach (through QBeach) on the LiDAR + bathymetry grid, compared with the empirical runup | **30/30 e lode** |

```{important}
A higher level does not compensate for a weak lower level. A carefully done Level 1 with a sound
discussion is worth more than a Level 3 built on profiles in the wrong vertical datum.
```

## Your path, step by step

Tick the steps as you go. Each step links to the page that explains it.

### Level 1 – Runup and inundation map (up to 25/30)

1. **Set up.** Get a Google account for Colab and Drive and download the base data
   ({doc}`getting-started/base-data`), install **QGIS** with the GRASS tools
   ({doc}`getting-started/software`). The notebooks run in Google Colab: nothing else to install
   (how to open them, save your copy and run them: {doc}`getting-started/notebooks`).
2. **Convert the profiles you use to Genova 1942** (Exercise 1 in
   {doc}`fundamentals/vertical-datums`, with Excel or Python). Output: `Gxx_G42.csv` with
   `profile, x, y, dist_m, H_G42` (`x`, `y` in UTM 33N, needed for the map).
3. **Choose your storm** ({doc}`modelling/event-selection`).
4. **Waves**: run the Colab notebook **01 – Offshore waves** ({doc}`data/waves`). Output:
   `waves_event_<start>_<end>.csv`, the storm list and the return levels of $H_s$.
5. **Water levels**: download the Venice tide-gauge data for your event
   ({doc}`data/water-levels`).
6. **Runup**: run the Colab notebook **02 – Runup on the transects**, Part A
   ({doc}`modelling/runup`). Output: total water level, storm impact regime and inland limit
   of the water on each of your profiles, and the water levels and seed points for QGIS.
7. **LiDAR**: download the DTM tiles that cover the model area (AOI) and prepare the DTM in
   QGIS ({doc}`data/lidar`).
8. **Inundation map** in QGIS with `r.lake` ({doc}`modelling/inundation-maps`). Output: map of
   the area reached by the water during your storm inside the AOI, with the spread of the runup
   models, and the comparison between LiDAR and GNSS.
9. **Write the report** ({doc}`reference/deliverables`).

### Level 2 – + Sea-level rise (up to 27/30)

10. **Download the projections** for the Venice tide gauge from the NASA Sea Level Projection
    Tool ({doc}`data/sea-level-rise`).
11. **Run Part B of notebook 02** ({doc}`modelling/slr-scenario`): the same storm with the sea
    level of at least **two scenarios** (e.g. SSP1-2.6 and SSP5-8.5) and **two target years**
    (e.g. 2050 and 2100), with the likely range.
12. **Future inundation maps**: run `r.lake` in QGIS with the water levels of each scenario and
    year ({doc}`modelling/inundation-maps`).

### Level 3 – + XBeach (up to 30 e lode)

13. **Install QBeach and XBeach** ({doc}`getting-started/software`).
14. **Merge the LiDAR with the provided bathymetry** into one surface of the model area
    ({doc}`modelling/topobathy-merge`) and build the XBeach grid on it.
15. **Run XBeach** with the forcing written by notebook 02 (`forcing_event_G42.csv`)
    ({doc}`modelling/xbeach-qbeach`). Compare the modelled runup and erosion with the empirical
    results of Level 1, and the XBeach flooded area with your inundation map. Running XBeach also
    with the sea level of Level 2 is a plus.

## What you hand in

One report per group (PDF, maximum 10 pages plus figures) and a ZIP with the files needed to
reproduce your results. The structure of the report and the list of files are in
{doc}`reference/deliverables`. Sections that belong to a level you did not attempt are simply
left out.

## How the work is assessed

The table gives an idea of what matters at each level. It is a guide, not a points grid.

| Criterion | What we look for | Weight |
|---|---|---|
| **Vertical datums** | All data in Genova 1942; the conversions are explained and checked (your *N*, ZMPS → Genova 1942, time zones) | high |
| **Data and event** | The event is well chosen and described (waves, water level, timing of the peaks, how rare it was) | medium |
| **Runup and impact** | $\beta$, dune foot and crest are justified; several runup models are compared; the regime and inland limit of the water are reported for each profile | high |
| **Inundation map** | The map is correct and readable (datum, legend, scale); the spread of the models is shown; the difference between LiDAR and GNSS is discussed | high |
| **Uncertainty** | You say which uncertainty dominates (datum, slope, runup model, projections) and how large it is | high |
| **Sea-level rise** (Level 2) | Correct use of the projections (reference period, tide-gauge location, likely range); future inundation maps clearly compared with today | medium |
| **XBeach** (Level 3) | Sensible grid and forcing; results checked against the empirical runup and the GNSS profiles; limits discussed | medium |
| **Report** | Clear figures with units and datums, concise text, reproducible files | medium |

```{tip}
The *lode* is for Level 3 work that goes beyond running the model: a critical comparison
between XBeach and the empirical formulas, a sensitivity test, or a well-argued discussion of
what the results mean for the management of this beach.
```

## Teamwork and timing

Groups of **4 students** (at least 3) are assigned on **Moodle**. All groups can use all the GNSS
profiles (datasets G01–G06): model **at least three profiles**, choose which ones and say why in the
report. Several groups may choose the same storm; tell the instructor your storm in class. Each group
writes its own report; waves, water levels, LiDAR and bathymetry can be shared between groups.
**What is graded is the final report.** If needed, the instructor may ask the members of the group a
few questions on the report, also to differentiate the marks. Deadlines are announced on Moodle.
