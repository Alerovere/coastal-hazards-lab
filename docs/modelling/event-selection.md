# Choosing a storm event

```{admonition} At a glance
:class: note
**Step 3** · Level 1 · notebook 01 and the Comune di Venezia lists

**You need:** the storm list of notebook 01

**You get:** the start and end of your event (UTC), which you tell the instructor in class
```

Each group chooses **one event** to model and tells the instructor in class. Several groups may
choose the same event. It does not need to be exceptional: a moderate
storm with a well-documented water level is often more instructive than a record one.

## Constraints

- **After 1985**, because the wave reanalysis starts in 1985.
- Water levels must be available (offshore platform from 1983; Punta della Salute much earlier).
- XBeach runs are slow: model **1–3 days** around the peak, not weeks.

## How to find candidates

1. **High water levels.** The Comune di Venezia and ISPRA publish the lists of the highest tides
   (*acque alte*) recorded at Punta della Salute, with date and maximum level above ZMPS.
   Levels ≥ 110 cm above ZMPS are considered *acqua alta*; ≥ 140 cm *exceptional*.
2. **High waves.** Notebook 01 ({doc}`../data/waves`) lists all the storms of the wave
   reanalysis at Cavallino (peaks above the 99th percentile of $H_s$), with peak height,
   period and direction, and tells you the return period of each peak.
3. **Both together.** The most damaging events for the beach combine a surge and large
   waves. In the northern Adriatic this typically happens with *Scirocco* (SE wind blowing
   along the Adriatic). *Bora* storms bring short, steep waves from ENE with lower surges.

Well-known examples to start from (check dates and values in the data!):
the Vaia storm of **29 October 2018**, and the *Acqua Granda* of **12 November 2019**.

## Define the event window

For the chosen event:

- plot water level (Genova 1942) and $H_s$ on the same time axis;
- choose a window that starts before the rise of both and ends after the decay
  (typically 24–72 h);
- note the time of the peak water level and of the peak wave height: do they coincide?

Write the window in notebook 01 (it saves the waves of the event) and in notebook 02 (it
merges waves and water level and saves the forcing file `forcing_event_G42.csv`, which you
can also load into QBeach).
