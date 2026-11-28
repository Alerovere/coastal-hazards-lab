"""Empirical runup, total water level and storm impact regime on beach profiles.

Inputs
  --profiles  CSV with one row per point: profile ID, cross-shore distance (m, increasing
              LANDWARD) and elevation in Genova 1942 (m).
  --forcing   CSV from water_levels.py: time_utc, wl_G42_m, Hs_m, Tp_s.

For each profile and time step:  TWL = SWL + R2  (R2 from py-wave-runup models).
The storm impact regime (Sallenger, 2000) compares R_high = TWL and R_low with the dune
foot (D_low) and dune crest (D_high) of each profile.

Example
-------
python runup_transects.py --profiles G04_G42.csv --forcing forcing_event.csv \
       --profile-col profile --dist-col dist_m --z-col H_G42 --out runup_G04
"""
import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from py_wave_runup import models

MODELS = {"Stockdon2006": models.Stockdon2006, "Holman1986": models.Holman1986,
          "Nielsen2009": models.Nielsen2009, "Power2018": models.Power2018}


def foreshore_slope(d, z, zmin, zmax):
    """Linear-fit slope of the profile between elevations zmin and zmax."""
    m = (z >= zmin) & (z <= zmax)
    if m.sum() < 2:
        return np.nan
    return abs(np.polyfit(d[m], z[m], 1)[0])


def dune_crest_and_foot(d, z):
    """Crest = highest point. Foot = point farthest below the chord shoreline-crest."""
    ic = int(np.argmax(z))
    sea = np.where(z[:ic + 1] >= 0)[0]
    i0 = sea[0] if len(sea) else 0
    if ic - i0 < 2:
        return z[ic], z[i0]
    seg_d, seg_z = d[i0:ic + 1], z[i0:ic + 1]
    chord = seg_z[0] + (seg_z[-1] - seg_z[0]) * (seg_d - seg_d[0]) / (seg_d[-1] - seg_d[0])
    return z[ic], seg_z[int(np.argmax(chord - seg_z))]


def regime(r_high, r_low, d_low, d_high):
    if r_low is not None and r_low >= d_high:
        return "inundation"
    if r_high >= d_high:
        return "overwash"
    if r_high >= d_low:
        return "collision"
    return "swash"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--profiles", required=True)
    p.add_argument("--forcing", required=True)
    p.add_argument("--profile-col", default="profile")
    p.add_argument("--dist-col", default="dist_m")
    p.add_argument("--z-col", default="H_G42")
    p.add_argument("--beta", type=float, help="foreshore slope (tan beta); measured on each profile if omitted")
    p.add_argument("--beta-range", nargs=2, type=float, default=[-0.5, 1.0], metavar=("ZMIN", "ZMAX"),
                   help="elevation band (m G42) used to measure the slope (default -0.5 1.0)")
    p.add_argument("--d50", type=float, default=0.0002, help="grain size for Power2018 roughness, m")
    p.add_argument("--models", nargs="+", default=["Stockdon2006", "Holman1986", "Nielsen2009"],
                   choices=list(MODELS))
    p.add_argument("--out", default="runup")
    a = p.parse_args()

    prof = pd.read_csv(a.profiles)
    f = pd.read_csv(a.forcing, parse_dates=["time_utc"]).dropna(subset=["wl_G42_m", "Hs_m", "Tp_s"])
    rows, series = [], []

    for pid, g in prof.groupby(a.profile_col):
        g = g.sort_values(a.dist_col)
        d, z = g[a.dist_col].to_numpy(float), g[a.z_col].to_numpy(float)
        beta = a.beta or foreshore_slope(d, z, *a.beta_range)
        d_high, d_low = dune_crest_and_foot(d, z)
        if not np.isfinite(beta):
            print(f"profile {pid}: cannot measure the slope, pass --beta"); continue

        for name in a.models:
            n = len(f)
            kw = dict(Hs=f["Hs_m"].values, Tp=f["Tp_s"].values, beta=np.full(n, beta))
            if name == "Power2018":
                kw["r"] = np.full(n, a.d50)
            m = MODELS[name](**kw)
            r2 = np.asarray(m.R2, float)
            twl = f["wl_G42_m"].values + r2
            r_low = None
            if name == "Stockdon2006":
                swash = np.hypot(np.asarray(m.sinc, float), np.asarray(m.sig, float))
                r_low = twl - swash
            i = int(np.nanargmax(twl))
            rows.append(dict(profile=pid, model=name, beta=round(beta, 4),
                             D_low=round(d_low, 2), D_high=round(d_high, 2),
                             SWL_at_peak=round(f["wl_G42_m"].values[i], 2), R2_at_peak=round(r2[i], 2),
                             TWL_max=round(twl[i], 2), time_of_max=f["time_utc"].iloc[i],
                             regime=regime(twl[i], None if r_low is None else r_low[i], d_low, d_high)))
            series.append(pd.DataFrame({"time_utc": f["time_utc"], "profile": pid, "model": name,
                                        "SWL_G42": f["wl_G42_m"].values, "R2": r2, "TWL_G42": twl}))

        # figure: profile with SWL and max TWL of each model
        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(d, z, "k.-", ms=3, label=f"profile {pid}")
        ax.axhline(f["wl_G42_m"].max(), color="tab:blue", ls="--", label="max SWL")
        for r in [r for r in rows if r["profile"] == pid]:
            ax.axhline(r["TWL_max"], lw=1, label=f"max TWL {r['model']}")
        ax.axhline(d_low, color="0.6", ls=":", label="dune foot")
        ax.axhline(d_high, color="0.3", ls=":", label="dune crest")
        ax.set(xlabel="cross-shore distance (m, landward)", ylabel="elevation (m Genova 1942)",
               title=f"Profile {pid} – beta = {beta:.3f}")
        ax.legend(fontsize=7, ncol=2)
        fig.tight_layout()
        fig.savefig(f"{a.out}_profile_{pid}.png", dpi=150)
        plt.close(fig)

    summary = pd.DataFrame(rows)
    summary.to_csv(f"{a.out}_summary.csv", index=False)
    if series:
        ts = pd.concat(series)
        ts[["SWL_G42", "R2", "TWL_G42"]] = ts[["SWL_G42", "R2", "TWL_G42"]].round(3)
        ts.to_csv(f"{a.out}_timeseries.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
