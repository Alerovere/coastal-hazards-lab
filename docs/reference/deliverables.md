# What to hand in

One report per group (PDF, maximum 10 pages plus figures) and a ZIP with the files needed to
reproduce your results (no raw downloads: list them with links and dates instead).

## Report structure

1. **Event** – date, meteorological setting (Scirocco/Bora), maximum water level (ZMPS and
   Genova 1942), peak $H_s$, $T_p$, direction; figure with the forcing time series.
2. **Data and datums** – table of all datasets with source, date, resolution and native datum;
   how you converted each of them to Genova 1942; your value of *N* and its uncertainty.
3. **Topo-bathymetry** – the merged elevation surface, the junctions between datasets, and the
   GNSS–LiDAR comparison (stable surfaces vs beach).
4. **XBeach** – grid, parameters, forcing; erosion maps and profiles; eroded volumes; runup.
5. **Empirical runup** – $\beta$, models used, TWL time series, storm impact regime for each profile.
6. **(Optional) Sea-level rise** – scenario, $\Delta SL$, change of regime.
7. **Uncertainty and discussion** – which uncertainty dominates your result? What would you
   measure next to reduce it?

## Files

- Converted GNSS profiles (Genova 1942) with your computation of *N*;
- forcing CSV used in QBeach;
- XBeach input files (`params.txt`, `bed.dep`, `x.grd`, `y.grd`, tide and wave files);
- the scripts or QGIS models you used, if different from the ones in this repository.
