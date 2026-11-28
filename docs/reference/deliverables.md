# What to hand in

One report per group (PDF, maximum 10 pages plus figures) and a ZIP with the files needed to
reproduce your results (no raw downloads: list them with links and dates instead).
Sections marked *Level 2* or *Level 3* are written only if you attempted that level
(see {doc}`../assignment` for the levels and the grading).

## Report structure

1. **Event** – date, meteorological setting (Scirocco/Bora), maximum water level (ZMPS and
   Genova 1942), peak $H_s$, $T_p$, direction; figure with the forcing time series.
2. **Data and datums** – table of all datasets with source, date, resolution and native datum;
   how you converted each of them to Genova 1942; your value of *N* and its uncertainty.
3. **Empirical runup** – $\beta$, dune foot and crest, models used, TWL time series, storm impact
   regime and inland limit of the water for each profile.
4. **Inundation map** – map of the area reached by the water on the LiDAR, with the spread of the
   runup models; flooded area; comparison between LiDAR and GNSS and what it means for the map.
5. **Sea-level rise** (Level 2) – scenarios, target years, $\Delta SL$ (median and likely range),
   change of TWL and regime, future inundation maps and flooded areas.
6. **XBeach** (Level 3) – the merged LiDAR + bathymetry grid and how you filled the gap at the
   shoreline; parameters and forcing; erosion maps and profiles; eroded volumes; runup and flooded
   area compared with the empirical results.
7. **Uncertainty and discussion** – which uncertainty dominates your result? What would you
   measure next to reduce it?

## Files

- Converted GNSS profiles (Genova 1942, with `x`, `y`) with your computation of *N*;
- the list of the LiDAR tiles you used (names and product year);
- the outputs of the notebooks: `waves_event_*.csv`, `forcing_event_G42.csv` and the ZIP
  `runup_<group>_results.zip` written by notebook 02 (with Part B, if you did Level 2);
- the inundation rasters produced by `r.lake` (GeoTIFF) and the QGIS project with the print layouts;
- the NASA projection file you used (Level 2);
- XBeach input files (`params.txt`, `bed.dep`, `x.grd`, `y.grd`, tide and wave files) (Level 3);
- the scripts or QGIS models you used, if different from the ones in this repository.
