# Sea-level rise projections (IPCC AR6)

```{admonition} At a glance
:class: note
**Step 10** · Level 2 · NASA Sea Level Projection Tool

**You need:** nothing: a web browser

**You get:** the `.xlsx` file of the projections at the Venice tide gauge
```

To explore what the same storm would do in the future, use the regional sea-level projections
of the IPCC Sixth Assessment Report (AR6), distributed by NASA through the **Sea Level
Projection Tool**: <https://sealevel.nasa.gov/ipcc-ar6-sea-level-projection-tool>

## 1. Download the projections for Venice

1. Open the tool and zoom on the northern Adriatic.
2. Click the **tide-gauge marker of Venice** (*Venezia – Punta della Salute*), not a point of the
   offshore grid. If more than one marker appears near Venice, note which one you use and its
   PSMSL ID: it is written in the name of the file you download.
3. The page of the location opens with the time series of the projected sea-level change for
   each scenario. Explore it: change scenario, switch on the individual contributions
   (thermal expansion, glaciers, ice sheets, land water storage, **vertical land motion**) and
   note which ones dominate in Venice.
4. Scroll to the data download (*Get data → Download all data for this location*) and choose the
   **Excel (`.xlsx`)** format.
5. Put the file, without renaming it, in your Drive folder `coastal_lab`, next to the other input
   files of notebook 02.

```{note}
The interface of the tool changes from time to time. If the buttons have different names, look
for the option that downloads **all the data for the selected location** as a spreadsheet.
```

## 2. What is in the file

The sheet **Total** contains one row per scenario, confidence level and quantile, and one
column per decade from 2020 to 2150:

| Column | Meaning |
|---|---|
| `scenario` | SSP scenario: `ssp119`, `ssp126`, `ssp245`, `ssp370`, `ssp585` |
| `confidence` | `medium` (processes projected with medium confidence) or `low` (includes ice-sheet processes that are deeply uncertain: high-end, low-likelihood outcomes) |
| `quantile` | 5, 17, 50, 83, 95: the **median** is 50, the **likely range** is 17–83 |
| `2020` … `2150` | projected sea-level change, in metres |

The file may contain other sheets with the individual contributions. Notebook 02 reads the sheet *Total* and uses
the **medium-confidence** projections. If you also want to discuss the low-confidence, high-end
case, add it in your report as a separate sensitivity test.

## 3. What the numbers mean

- Projections are **changes relative to the 1995–2014 average** sea level (centred on 2005),
  not elevations in Genova 1942.
- At tide-gauge locations the total includes **vertical land motion** (subsidence), which is
  important in Venice. Compare it with Trieste, a few tens of kilometres away on more stable
  ground.
- They are changes of **mean** sea level: storm surge, tide and waves come on top.

## 4. How to apply them to your storm

Your event already happened at the sea level of its own year $Y_e$, so to move it to a target
year $Y_t$ you add only the rise **between $Y_e$ and $Y_t$**, for each quantile $q$:

$$
\Delta SL_q = SL_q(Y_t) - SL_q(Y_e)
$$

The projections start in 2020. For $SL_q(Y_e)$ notebook 02 interpolates linearly between
$SL = 0$ in 2005 (the centre of the reference period, by definition) and the first projected
decade; for events before 2005 it extrapolates the same rate backwards (so $SL_q(Y_e)$ is
negative and $\Delta SL_q$ is larger than $SL_q(Y_t)$).

```{admonition} Example
:class: tip
Event of November 2019, target year 2100, scenario SSP2-4.5: if the median projection at the
Venice tide gauge is 0.08 m in 2020 and 0.75 m in 2100, then
$SL_{50}(2019.9) \approx 0.08 \times 14.9/15 \approx 0.079$ m and
$\Delta SL_{50} \approx 0.75 - 0.079 \approx 0.67$ m.
These are illustrative numbers: use the values in your file.
```

An alternative, which you can discuss in the report, is to estimate the sea level of the event
year from the observed trend of the Venice tide gauge (annual means of the record you
downloaded) instead of the projections.

Report the **median** and the **likely range** of $\Delta SL$ and of your results, and explain your
choice of scenarios and years. Then go to {doc}`../modelling/slr-scenario`.
