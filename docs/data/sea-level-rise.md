# Sea-level rise projections (IPCC AR6)

To explore how the same storm would affect the beach in the future, use the regional
sea-level projections of the IPCC Sixth Assessment Report (AR6), distributed by NASA.

## The NASA Sea Level Projection Tool

<https://sealevel.nasa.gov/ipcc-ar6-sea-level-projection-tool>

1. In the map, choose the **Venice** tide-gauge location (or the closest coastal point to
   Cavallino-Treporti).
2. Choose a scenario (**SSP1-2.6**, **SSP2-4.5**, **SSP5-8.5**, …) and a decade
   (for example 2050 or 2100).
3. Read or download the **median** and the **likely range** (17th–83rd percentile) of the
   projected **total** sea-level change.

## What the numbers mean

- Projections are **changes relative to the 1995–2014 average** sea level, in metres.
- At tide-gauge locations the total includes **vertical land motion** (subsidence), which is
  important in Venice.
- They are changes of **mean** sea level: storm surge, tide and waves come on top.

## How to use them

To move your event into the future, add to the still water level of the event the projected
rise **between the year of the event $Y_e$ and the target year $Y_t$**:

- if $Y_e \geq 2020$ (first decade of the projections): $\Delta SL = SL_{proj}(Y_t) - SL_{proj}(Y_e)$,
  interpolating linearly between decades;
- if the event is older: $\Delta SL = SL_{proj}(Y_t) - \Delta SL_{obs}(2005 \rightarrow Y_e)$,
  where $\Delta SL_{obs}$ is the change of Venice mean sea level between 2005 (centre of the
  reference period) and the event year, estimated from the observed trend (it is negative for
  events before 2005).

Report the median and the likely range, and explain your choice.

Then repeat the runup and, if time allows, the XBeach run ({doc}`../modelling/slr-scenario`).
