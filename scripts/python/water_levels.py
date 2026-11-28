"""Prepare the still-water-level forcing from a Venice tide-gauge file.

Reads a CSV from the Comune di Venezia archive (Piattaforma Acqua Alta or Punta della Salute),
then:
  * converts the time from solar time UTC+1 to UTC,
  * converts the level from ZMPS to Genova 1942 (H_G42 = H_ZMPS - 0.2356 m),
  * converts cm to m if needed,
  * cuts the event window, and optionally adds a sea-level rise offset,
  * optionally merges the wave CSV written by download_waves.py (nearest hour).

Output columns: time_utc, wl_ZMPS_m, wl_G42_m [, Hs_m, Tp_s, Tm02_s, dir_from_deg]

Example
-------
python water_levels.py --input Piattaforma_2019.csv --start 2019-11-10 --end 2019-11-15 \
       --waves waves_event.csv --out forcing_event.csv
"""
import argparse

import pandas as pd

ZMPS_TO_G42 = -0.2356    # m: H_G42 = H_ZMPS + ZMPS_TO_G42 (IGM benchmark 0170#_D01_003#)


def guess_columns(df):
    time_col = next((c for c in df.columns if any(k in c.lower() for k in ("data", "date", "time", "ora"))),
                    df.columns[0])
    numeric = [c for c in df.columns if c != time_col and pd.to_numeric(
        df[c].astype(str).str.replace(",", "."), errors="coerce").notna().mean() > 0.5]
    level_col = next((c for c in numeric if any(k in c.lower() for k in ("liv", "level", "marea", "tide"))),
                     numeric[0] if numeric else None)
    return time_col, level_col


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", required=True, help="tide-gauge CSV (';' separated)")
    p.add_argument("--start", required=True, help="start of the event window, YYYY-MM-DD[ HH:MM] (UTC)")
    p.add_argument("--end", required=True, help="end of the event window, YYYY-MM-DD[ HH:MM] (UTC)")
    p.add_argument("--out", default="forcing_event.csv")
    p.add_argument("--waves", help="wave CSV from download_waves.py, to merge")
    p.add_argument("--time-col", help="name of the date-time column (guessed if omitted)")
    p.add_argument("--level-col", help="name of the water-level column (guessed if omitted)")
    p.add_argument("--utc-offset", type=float, default=1.0,
                   help="hours to SUBTRACT to get UTC (default 1: files are in UTC+1 all year)")
    p.add_argument("--units", choices=["auto", "m", "cm"], default="auto")
    p.add_argument("--slr", type=float, default=0.0, help="sea-level rise to add, m (default 0)")
    a = p.parse_args()

    df = pd.read_csv(a.input, sep=";", dtype=str, encoding_errors="replace")
    df.columns = [c.strip() for c in df.columns]
    tcol, lcol = guess_columns(df)
    tcol, lcol = a.time_col or tcol, a.level_col or lcol
    print(f"Using columns: time = '{tcol}', level = '{lcol}'")

    t = pd.to_datetime(df[tcol].str.strip(), dayfirst=True, errors="coerce")
    z = pd.to_numeric(df[lcol].str.replace(",", ".").str.strip(), errors="coerce")
    wl = pd.DataFrame({"wl_ZMPS_m": z.values}, index=t - pd.Timedelta(hours=a.utc_offset)).dropna()
    wl = wl[~wl.index.isna()].sort_index()
    wl.index.name = "time_utc"

    units = a.units
    if units == "auto":
        units = "cm" if wl["wl_ZMPS_m"].abs().max() > 5 else "m"
        print(f"Units detected: {units}")
    if units == "cm":
        wl["wl_ZMPS_m"] /= 100.0

    wl = wl.loc[pd.Timestamp(a.start): pd.Timestamp(a.end) + pd.Timedelta(hours=23, minutes=59)
                if len(a.end) <= 10 else pd.Timestamp(a.end)]
    if wl.empty:
        raise SystemExit("No data in the requested window: check dates and columns.")

    wl["wl_ZMPS_m"] += a.slr
    wl["wl_G42_m"] = wl["wl_ZMPS_m"] + ZMPS_TO_G42

    if a.waves:
        w = pd.read_csv(a.waves, parse_dates=["time_utc"]).sort_values("time_utc")
        wl = pd.merge_asof(wl.reset_index(), w, on="time_utc", direction="nearest",
                           tolerance=pd.Timedelta("90min")).set_index("time_utc")

    wl.round(3).to_csv(a.out, date_format="%Y-%m-%d %H:%M:%S")
    peak = wl["wl_G42_m"].idxmax()
    print(f"Saved {len(wl)} records to {a.out}")
    print(f"Max still water level: {wl['wl_ZMPS_m'].max():.2f} m ZMPS = "
          f"{wl['wl_G42_m'].max():.2f} m Genova 1942 at {peak} UTC"
          + (f" (includes +{a.slr:.2f} m of sea-level rise)" if a.slr else ""))


if __name__ == "__main__":
    main()
