# The same storm with future sea level

```{admonition} At a glance
:class: note
**Step 11** · Level 2 · notebook 02, Part B (Colab)

**You need:** the inputs of Part A and the NASA `.xlsx` file

**You get:** tables and figures with future sea level and `rlake_levels_SLR.csv` for the maps of step 12
```

You need: the inputs of Part A of notebook 02 ({doc}`runup`) and the `.xlsx` file of the NASA Sea
Level Projection Tool for the Venice tide gauge ({doc}`../data/sea-level-rise`).

## Minimum requirements

- at least **two scenarios**, a low and a high one (e.g. SSP1-2.6 and SSP5-8.5);
- at least **two target years** (e.g. 2050 and 2100);
- for each combination, the **median** and the **likely range** (17th–83rd percentile);
- the **future inundation maps** of each combination (QGIS `r.lake`, {doc}`inundation-maps`).

## With notebook 02, Part B

1. In the Part B settings write the scenarios (`SCENARIOS = "ssp126, ssp245, ssp585"`) and the
   target years (`TARGET_YEARS = "2050, 2100"`), and check that `SLR_XLSX` matches your file.
2. The notebook computes $\Delta SL_q$ for each scenario, year and quantile
   (`slr_offsets.csv`), as explained in {doc}`../data/sea-level-rise`.
3. It adds $\Delta SL_q$ to the still water level of your event, recomputes the runup ensemble on
   every profile and tabulates, for each case, the median maximum TWL and how many models give
   overwash or inundation (`slr_table_by_profile.csv`, `runup_summary_SLR.csv`).
4. It plots, for each profile, the maximum TWL today and in each future case against the dune
   foot and crest (`profile_<id>_SLR.png`).
5. It writes the forcing files with the median $\Delta SL$ (`forcing_event_G42_<scenario>_<year>.csv`),
   ready for QBeach if you also run XBeach with future sea level (Level 3).
6. It writes `rlake_levels_SLR.csv`: the water levels (median runup model, 17th, 50th and 83rd
   percentile of the projections) to map each scenario and year in QGIS with `r.lake`
   ({doc}`inundation-maps`).

Without the notebooks: add $\Delta SL$ to the still water level with
`water_levels.py --slr 0.45` (for example) and repeat the runup with `runup_transects.py`.

## Questions for your report

- From which scenario and year do your profiles move to the next impact regime?
- How large is the uncertainty of the projections (likely range) compared with the spread
  between runup models?
- Why do we take the projection at the **tide gauge** and not at an offshore grid point?
- The main assumption: the beach and the dunes are kept as they are today. In reality they will
  respond (erode, migrate, or be nourished) as sea level rises. How would that change your
  conclusions?
