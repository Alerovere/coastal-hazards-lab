# Waves: Copernicus Mediterranean reanalysis

Offshore wave conditions come from the **Mediterranean Sea Waves Reanalysis**
(`MEDSEA_MULTIYEAR_WAV_006_012`) of the Copernicus Marine Service.

| Property | Value |
|---|---|
| Model | WAM 4.6.2 forced by ERA5 winds |
| Period | from January 1985, hourly (continued by an *interim* dataset close to present) |
| Resolution | 1/24° (about 4.6 km in latitude) |
| Useful variables | `VHM0` significant wave height (m), `VTPK` peak period (s), `VTM02` mean period (s), `VMDR` mean direction (°, *coming from*, clockwise from North) |

Product page: <https://data.marine.copernicus.eu/product/MEDSEA_MULTIYEAR_WAV_006_012/description>

```{important}
Waves are available only **from 1985 onwards**. Choose an event after that date (see
{doc}`../modelling/event-selection`). Water levels in Venice go back much further.
```

## 1. Create an account and log in

Register (free) at <https://data.marine.copernicus.eu/register>, then store your credentials
once on your computer:

```bash
copernicusmarine login
```

## 2. Choose the extraction point

Use a model grid point **offshore** of the beach, in water deeper than about 10–15 m, so that
the waves are not yet modified by the nearshore seabed. A good starting point for
Cavallino-Treporti is around **45.40° N, 12.52° E**. Check on the Copernicus *MyOcean
Viewer* that the point is a sea point of the model grid, and note its depth (dataset
`…_staticbathy`): it will be the depth of the offshore boundary of your XBeach model.

## 3. Download with the script

`scripts/python/download_waves.py` downloads a small box around your point for the dates of
your event and writes a CSV with the time series at the nearest sea point:

```bash
python scripts/python/download_waves.py --lat 45.40 --lon 12.52 \
       --start 2019-11-10 --end 2019-11-15 --out waves_event.csv
```

The CSV has the columns `time_utc, Hs_m, Tp_s, Tm02_s, dir_from_deg`.

```{note}
Copernicus periodically merges and renames datasets. If the script reports that the dataset
ID does not exist, open the *Data access* tab of the product page, copy the ID of the hourly
reanalysis dataset (or of the *interim* dataset for the most recent months) and pass it with
`--dataset-id`.
```

## 4. From reanalysis to XBeach boundary conditions

| XBeach (JONSWAP) | From the reanalysis |
|---|---|
| `Hm0` | `VHM0` |
| `Tp` | `VTPK` |
| `mainang` | `VMDR` (nautical convention, direction the waves come *from*) |
| `gammajsp`, `s` | not in the reanalysis: keep the QBeach defaults (peak enhancement 3.3, spreading 10) unless you can justify other values |

Check in the files written by QBeach (`params.txt`, `jonswap.txt`) how the wave direction is
interpreted relative to your grid, and that waves arrive at the offshore boundary from the sea.

## Questions for your report

- How does the offshore significant wave height of your event compare with the climate of the
  site? (Download one or more years and compute, for example, the 99th percentile of `VHM0`.)
- Was it a *Scirocco* (from SE) or a *Bora* (from NE–ENE) event? Why does this matter for the
  Cavallino coast?
