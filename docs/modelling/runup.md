# Empirical runup and coastal inundation (py-wave-runup)

XBeach is expensive; empirical formulas are fast and let you test many conditions.
[py-wave-runup](https://py-wave-runup.readthedocs.io) implements the most used published
runup models, for example `Stockdon2006` (the most widely used), `Power2018`, `Holman1986`,
`Nielsen2009`.

```python
from py_wave_runup import models
sto06 = models.Stockdon2006(Hs=4, Tp=12, beta=0.1)
sto06.R2      # 2% exceedance runup (m above the still water level)
sto06.setup   # wave setup
sto06.sinc    # incident swash
sto06.sig     # infragravity swash
```

## Total water level

At every time step of your event:

$$
TWL(t) = SWL(t) + R_{2\%}(t)
$$

- $SWL$: still water level in **Genova 1942** (from the tide gauge, {doc}`../data/water-levels`);
- $R_{2\%}$: runup from the empirical model, using offshore $H_s$ and $T_p$ and the beach slope
  $\beta$ of your profile.

**Beach slope.** Measure $\beta$ on your GNSS profile, as the slope of the foreshore around the
waterline (for example between −0.5 and +1.0 m Genova 1942). Runup is very sensitive to it:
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

Here $R_{high} = SWL + R_{2\%}$ and $R_{low} = SWL + \text{setup} - \text{swash}/2$ (an approximation).

## The script

`scripts/python/runup_transects.py` reads your converted profiles and the forcing CSV, computes
$R_{2\%}$ with one or more models, the TWL time series and the impact regime for each profile,
and plots the profile with the maximum TWL:

```bash
python scripts/python/runup_transects.py --profiles G04_G42.csv --forcing forcing_event.csv \
       --profile-col profile --dist-col dist_m --z-col H_G42 --beta 0.05 --out runup_G04
```

You prepare the profile file yourself (one row per point, with profile ID, cross-shore distance
and elevation in Genova 1942): it is the output of Exercise 1 in
{doc}`../fundamentals/vertical-datums`.

## Questions for your report

- Which regime did each of your profiles experience at the peak of the storm?
- How different are the results of different runup models? Which one would you trust here, and why?
- How do the empirical maximum runup and the XBeach runup compare?
- Map the inundated area: which parts of the beach and of the dunes are reached by the TWL?
