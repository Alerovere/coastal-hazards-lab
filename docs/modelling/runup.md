# Empirical runup and coastal inundation (py-wave-runup)

```{admonition} At a glance
:class: note
**Step 6** · Level 1 · notebook 02, Part A (Colab)

**You need:** `Gxx_G42.csv`, `waves_event_….csv`, the tide-gauge CSV

**You get:** the folder `runup_<group>/`: tables and figures for the report, `forcing_event_G42.csv`, `qgis_profiles_TWL.csv`, `rlake_levels_today.csv`, and a ZIP
```

Empirical runup formulas are fast and let you test many conditions on your own beach profiles.
[py-wave-runup](https://py-wave-runup.readthedocs.io) implements the most used published
runup models, for example `Stockdon2006` (the most widely used), `Holman1986`, `Nielsen2009`,
`Ruggiero2001`, `Vousdoukas2012`, `Atkinson2017`, `Senechal2011`, `Power2018`.

```python
from py_wave_runup import models
sto06 = models.Stockdon2006(Hs=4, Tp=12, beta=0.1)
sto06.R2      # 2% exceedance runup (m above the still water level)
sto06.setup   # wave setup
sto06.swash   # total swash height (incident + infragravity)
```

## Total water level

At every hour of your event:

$$
TWL(t) = SWL(t) + R_{2\%}(t)
$$

- $SWL$: still water level in **Genova 1942** (from the tide gauge, {doc}`../data/water-levels`);
- $R_{2\%}$: runup from the empirical model, using offshore $H_s$ and $T_p$ (from notebook 01)
  and the beach slope $\beta$ of your profile.

**Beach slope.** $\beta$ is measured on your GNSS profile as the slope of the foreshore around the
waterline (by default between −0.5 and +1.0 m Genova 1942). Runup is very sensitive to it:
test a range of values.

## Storm impact regime (Sallenger, 2000)

Compare the TWL with two elevations of your profile: the **dune foot** $D_{low}$ and the
**dune crest** $D_{high}$.

| Regime | Condition | What happens |
|---|---|---|
| Swash | $R_{high} < D_{low}$ | waves stay on the beach, sand returns after the storm |
| Collision | $D_{low} \le R_{high} < D_{high}$ | waves hit the dune: dune erosion |
| Overwash | $R_{high} \ge D_{high}$ | waves overtop the dune: landward sand transport |
| Inundation | $R_{low} \ge D_{high}$ | the barrier is submerged |

Here $R_{high} = TWL = SWL + R_{2\%}$ and $R_{low} = R_{high} - S$, where $S$ is the total swash
height of Stockdon et al. (2006).

## Notebook 02 – Runup on the transects

[**Open notebook 02 – Runup on the transects in Colab**](https://colab.research.google.com/github/Alerovere/coastal-hazards-lab/blob/main/notebooks/02_runup_transects.ipynb)
(`notebooks/02_runup_transects.ipynb`; you can also read it on this site:
{doc}`../notebooks/02_runup_transects`)

Save a copy in your Drive and put in the same Drive folder (default `My Drive/coastal_lab`, the
folder used by notebook 01):

| File | From |
|---|---|
| `Gxx_G42.csv` – the profiles you model: `profile, x, y, dist_m, H_G42` (`x`, `y` in UTM 33N; distance increasing **landward**). You can load several datasets at once with a wildcard, e.g. `G0*_G42.csv` | Exercise 1 of {doc}`../fundamentals/vertical-datums` |
| `waves_event_<start>_<end>.csv` | notebook 01 ({doc}`../data/waves`) |
| the tide-gauge CSV of your event year (ZMPS, UTC+1) | {doc}`../data/water-levels` |

**Part A** of the notebook (Level 1):

1. converts the tide-gauge level from ZMPS to Genova 1942 and from UTC+1 to UTC, and merges it
   with the waves (the merged file `forcing_event_G42.csv` is also the forcing for QBeach);
2. measures $\beta$, the dune foot and the dune crest of each profile. These automatic picks are a
   starting point: **check them on the figure** and correct them in the `MANUAL` dictionary if
   needed;
3. computes $R_{2\%}$, TWL and the impact regime for every hour, every profile and seven runup
   models;
4. reports, for each profile, the maximum TWL (range across models), the regime at the peak, the
   hours spent in each regime and the **inland limit** reached by the water, with a figure of the
   inundated part of the profile;
5. exports, for QGIS, the water levels (lowest, median and highest model) and a seed point on the
   beach of each profile (`qgis_profiles_TWL.csv`, `rlake_levels_today.csv`).

### What you get from Part A

| Result | File | Use it for |
|---|---|---|
| $\beta$, dune foot and crest of each profile | `runup_summary.csv`, `profiles_slope_dune.png` | section *Empirical runup* of the report |
| TWL and impact regime for every hour, profile and model | `runup_timeseries.csv`, `TWL_timeseries.png` | how the storm evolved; when the dune was hit |
| for each profile and model: maximum TWL and its hour, regime at the peak, hours in each regime, **inland limit** of the water | `runup_summary.csv` | the main numbers of the report |
| for each profile: lowest, median and highest maximum TWL among the models | `runup_ensemble_by_profile.csv`, `profile_<id>_TWL.png` | the uncertainty due to the choice of model; the key figure of each profile |
| water levels and seed points for the map | `rlake_levels_today.csv`, `qgis_profiles_TWL.csv` | step 8, `r.lake` in QGIS |
| water level and waves of the event in Genova 1942 and UTC | `forcing_event_G42.csv`, `forcing_event.png` | section *Event* of the report; XBeach forcing (Level 3) |

For each profile you can then write, for example: *"the maximum TWL is 2.1–2.9 m Genova 1942
depending on the model; the profile is in collision for 7 hours and the water reaches 48 m from
the seaward end"* (invented numbers: use yours). The notebook explains every column under
*How to read these results*.

**Next:** map the area reached by the water on the LiDAR in QGIS with `r.lake`
({doc}`inundation-maps`). This map is part of Level 1.

**Part B** (Level 2) repeats the analysis with future sea level: see {doc}`slr-scenario`.

All outputs are written to `runup_<group>/` in your Drive folder and zipped at the end.

### Alternative: command-line script

`scripts/python/runup_transects.py` does the core of Part A on your computer, starting from the
forcing CSV written by `water_levels.py`:

```bash
python scripts/python/runup_transects.py --profiles G04_G42.csv --forcing forcing_event.csv \
       --profile-col profile --dist-col dist_m --z-col H_G42 --out runup_group01
```

## Questions for your report

- Which regime did each of your profiles experience at the peak of the storm? For how many hours?
- How different are the results of different runup models? Which one would you trust here, and why?
- Is the peak TWL driven more by the water level or by the waves? Did the two peaks coincide?
- How sensitive are your results to $\beta$ and to the choice of dune foot and crest?
- Map the inundated area: which parts of the beach and of the dunes are reached by the TWL?
- (Level 3) How do the empirical maximum runup and the XBeach runup compare?
