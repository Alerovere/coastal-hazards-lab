# Optional: the same storm with future sea level

1. Choose a scenario and a target year ({doc}`../data/sea-level-rise`) and compute $\Delta SL$
   (median and likely range).
2. Add $\Delta SL$ to the still water level of your forcing file
   (`water_levels.py --slr 0.45`, for example, adds 0.45 m).
3. Repeat the runup analysis: how does the storm impact regime of your profiles change?
4. If time allows, repeat the XBeach run with the shifted water level, keeping the same bed.

Discuss the main assumption: the beach and the dunes are kept as they are today, while in
reality they will respond (erode, migrate, or be nourished) as sea level rises.
