"""Download a wave time series from the Copernicus Mediterranean wave reanalysis.

Downloads a small box around a point from MEDSEA_MULTIYEAR_WAV_006_012, picks the nearest
model sea point and writes a CSV with: time_utc, Hs_m, Tp_s, Tm02_s, dir_from_deg.

Requires a (free) Copernicus Marine account. Log in once with:  copernicusmarine login

Example
-------
python download_waves.py --lat 45.40 --lon 12.52 --start 2019-11-10 --end 2019-11-15 \
       --out waves_event.csv
"""
import argparse

import numpy as np
import pandas as pd

DEFAULT_DATASET = "cmems_mod_med_wav_my_4.2km_PT1H-i"   # hourly reanalysis (check product page)
VARIABLES = {"VHM0": "Hs_m", "VTPK": "Tp_s", "VTM02": "Tm02_s", "VMDR": "dir_from_deg"}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lat", type=float, required=True, help="latitude of the offshore point (deg N)")
    p.add_argument("--lon", type=float, required=True, help="longitude of the offshore point (deg E)")
    p.add_argument("--start", required=True, help="start date, YYYY-MM-DD (UTC)")
    p.add_argument("--end", required=True, help="end date, YYYY-MM-DD (UTC, inclusive)")
    p.add_argument("--out", default="waves_event.csv", help="output CSV")
    p.add_argument("--dataset-id", default=DEFAULT_DATASET,
                   help=f"Copernicus dataset ID (default {DEFAULT_DATASET}); use the interim "
                        "dataset ID for the most recent months")
    p.add_argument("--box", type=float, default=0.1, help="half size of the download box (deg)")
    a = p.parse_args()

    import copernicusmarine   # imported here so that --help works without the packages
    import xarray as xr

    nc = a.out.rsplit(".", 1)[0] + ".nc"
    copernicusmarine.subset(
        dataset_id=a.dataset_id,
        variables=list(VARIABLES),
        minimum_longitude=a.lon - a.box, maximum_longitude=a.lon + a.box,
        minimum_latitude=a.lat - a.box, maximum_latitude=a.lat + a.box,
        start_datetime=f"{a.start}T00:00:00", end_datetime=f"{a.end}T23:59:59",
        output_filename=nc,
    )

    ds = xr.open_dataset(nc)
    # nearest grid point that is a sea point (land points are NaN)
    hs = ds["VHM0"].isel(time=0)
    lat2, lon2 = np.meshgrid(ds["latitude"].values, ds["longitude"].values, indexing="ij")
    dist = np.hypot(lat2 - a.lat, (lon2 - a.lon) * np.cos(np.radians(a.lat)))
    dist[np.isnan(hs.values)] = np.inf
    i, j = np.unravel_index(np.argmin(dist), dist.shape)
    plat, plon = float(ds["latitude"][i]), float(ds["longitude"][j])
    print(f"Nearest sea point: {plat:.4f} N, {plon:.4f} E "
          f"({dist[i, j] * 111:.1f} km from the requested point)")

    pt = ds.isel(latitude=i, longitude=j)
    df = pd.DataFrame({new: pt[old].values for old, new in VARIABLES.items() if old in pt},
                      index=pd.to_datetime(pt["time"].values))
    df.index.name = "time_utc"
    df.round(3).to_csv(a.out)
    print(f"Saved {len(df)} hourly records to {a.out}")
    print(df.describe().round(2))


if __name__ == "__main__":
    main()
