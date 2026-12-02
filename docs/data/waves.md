# Waves: Copernicus Mediterranean reanalysis

```{admonition} At a glance
:class: note
**Step 4** · Level 1 · notebook 01 (Colab)

**You need:** a Copernicus Marine account and the dates of your event

**You get:** `waves_event_<start>_<end>.csv` (plus the wave climate, the storm list and return levels)
```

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

Register (free) at <https://data.marine.copernicus.eu/register> and activate the account from the
e-mail you receive. In **Colab** you do nothing else: notebook 01 asks for your username and
password when it starts the download. Only if you use the command-line script on your computer,
store your credentials once with:

```bash
copernicusmarine login
```

## 2. Choose the extraction point

Use a model grid point **offshore** of the beach, in water deeper than about 10–15 m, so that
the waves are not yet modified by the nearshore seabed. A good starting point for
Cavallino-Treporti is around **45.40° N, 12.52° E**. Check on the Copernicus *MyOcean
Viewer* that the point is a sea point of the model grid, and note its depth (dataset
`…_staticbathy`). The point does not have to coincide with the offshore boundary of the XBeach
model (the seaward edge of the AOI, at −15 to −16 m): at that distance from the coast the
offshore waves are practically the same.

## 3. Download and analyse the waves

### Option A (recommended): notebook 01 in Google Colab

[**Open notebook 01 – Offshore waves in Colab**](https://colab.research.google.com/github/Alerovere/coastal-hazards-lab/blob/main/notebooks/01_waves_Copernicus_MedSea.ipynb)
(`notebooks/01_waves_Copernicus_MedSea.ipynb`; you can also read it on this site:
{doc}`../notebooks/01_waves_Copernicus_MedSea`)

Save a copy in your Drive (*File → Save a copy in Drive*), then run the cells in order. The
notebook:

1. logs in to Copernicus Marine and downloads the hourly record (1985 → end of the reanalysis)
   at the nearest sea point to your virtual buoy;
2. plots the wave climate and the wave rose;
3. lists the storms (peaks above the 99th percentile of $H_s$, separated by at least 72 h)
   with their peak height, period and direction: use it to choose your event;
4. fits Gumbel and GEV distributions to the annual maxima, so you can say how rare your storm was;
5. cuts the window of your event and saves it as `waves_event_<start>_<end>.csv`;
6. optionally draws a map of $H_s$ over the northern Adriatic at the peak of your storm.

### Option B: command-line script

If you prefer to work on your computer, `scripts/python/download_waves.py` downloads a small box
around your point for the dates of your event and writes the same CSV:

```bash
python scripts/python/download_waves.py --lat 45.40 --lon 12.52 \
       --start 2019-11-10 --end 2019-11-15 --out waves_event.csv
```

Either way, the CSV has the columns `time_utc, Hs_m, Tp_s, Tm02_s, dir_from_deg`.

```{note}
Copernicus periodically merges and renames datasets. If the notebook or the script reports that
the dataset ID does not exist, open the *Data access* tab of the product page, copy the ID of the
hourly reanalysis dataset (or of the *interim* dataset for the most recent months) and paste it in
the notebook settings, or pass it to the script with `--dataset-id`.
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
