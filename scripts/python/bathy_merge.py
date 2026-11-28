"""Bathymetry of the Cavallino model area: SDB + ICESat-2 ATL24 + EMODnet, in Genova 1942.

    Z = B(x, y) + w(d) * A_sdb(x, y) + (1 - w(d)) * v(d) * R_ice(x, y)

B       backbone: ICESat-2 cross-shore profile P(d) near the shore, EMODnet DTM (shifted to the
        ICESat-2 / Genova 1942 datum) offshore, blended between D_P and D_E metres from shore
A_sdb   SDB anomaly: Bathymetrix-AI depth minus its own median at the same distance from shore
        (bars, troughs, alongshore changes)
w(d)    1 within W0 m of the shore, 0 beyond W1 m, linear between
v(d)    1 within R0 m of the shore, 0 beyond ICESAT_MAX_D, linear between (ICESat-2 fades out)
R_ice   smoothed residuals of the ICESat-2 points from B (local corrections offshore, where tracks pass)
d       distance from the shoreline of the Sentinel-2 land/water mask

Inputs (see README_bathymetry.md):
  --aoi        model area polygon (GeoJSON, any CRS): the grid covers its bounding box, cells outside
               the polygon are no data
  --sdb        Bathymetrix-AI depth, Genova 1942, UTM 33N, 10 m (GeoTIFF)
  --landwater  land/water mask of the same grid (1 = water)
  --atl24      ICESat-2 ATL24 seabed photons (CSV with lon, lat, H_Genova1942, traccia, set)
  --emodnet    EMODnet DTM clip referred to mean sea level (ESRI ASCII or GeoTIFF, EPSG:4326)

Example
-------
python bathy_merge.py --aoi AOI_model_Cavallino.geojson --sdb SDB_BathymetrixAI_G42_UTM33_10m.tif --landwater LandWater_mask_UTM33_10m.tif \
    --atl24 ATL24_fondale_Lido_Jesolo_training.csv ATL24_fondale_Lido_Jesolo_validation.csv \
    --emodnet EMODnet_E5_2024_MSL_Cavallino.asc --out bathy_AOI_G42_UTM33_10m.tif

Add --fit-on training to build the grid with the training tracks only and check it against the
validation tracks.
"""
import argparse
import json

import numpy as np
import pandas as pd
import rasterio
from pyproj import Transformer
from rasterio.features import geometry_mask
from rasterio.warp import reproject, transform_geom, Resampling
from rasterio.windows import from_bounds
from scipy import ndimage
from scipy.optimize import curve_fit
from scipy.spatial import cKDTree

RES = 10.0                                  # grid resolution (m), same as the SDB
PAD = 3000                                  # m around the AOI used for the statistics
JETTY_X = 299700                            # ICESat-2 points west of this x are in the Lido inlet
SEAM = 300000                               # x of the boundary between two Sentinel-2 tiles (m)
W0, W1 = 400, 700                           # SDB detail: full weight until W0, none from W1 (m)
D_P, D_E = 700, 1200                        # backbone: profile until D_P, EMODnet from D_E (m)
SIGMA, K = 200.0, 5.0                       # ICESat-2 residual smoothing (m) and shrinkage (points)
ICESAT_MAX_D = 1500                         # beyond this distance ICESat-2 does not see the bottom
R0 = 1000                                   # ICESat-2 corrections fade out between R0 and ICESAT_MAX_D (m)
R_MAX = 1.5                                 # largest local correction allowed (m)


def dean(d, a, m, c):
    """Cross-shore profile h = c - a d^m (Dean-type)."""
    return c - a * np.power(d, m)


def ramp(d, a, b):
    """0 at d <= a, 1 at d >= b, linear between."""
    return np.clip((d - a) / (b - a), 0, 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aoi", required=True, help="model area polygon (GeoJSON)")
    ap.add_argument("--sdb", required=True)
    ap.add_argument("--landwater", required=True)
    ap.add_argument("--atl24", nargs="+", required=True)
    ap.add_argument("--emodnet", help="EMODnet DTM clip (mean sea level); without it the profile is used everywhere")
    ap.add_argument("--fit-on", help="build with the rows whose column 'set' has this value (e.g. training)")
    ap.add_argument("--no-sdb", action="store_true", help="do not use the SDB detail (for comparison)")
    ap.add_argument("--out", default="bathy_AOI_G42_UTM33_10m.tif")
    a = ap.parse_args()

    # ---------------------------------------------------------------- model area (AOI)
    gj = json.load(open(a.aoi))
    crs_name = gj.get("crs", {}).get("properties", {}).get("name", "EPSG:4326")
    src_crs = "EPSG:4326" if "CRS84" in crs_name or "4326" in crs_name else crs_name
    aoi = transform_geom(src_crs, "EPSG:32633", gj["features"][0]["geometry"])
    xy = np.array(aoi["coordinates"][0])
    x0, y0 = np.floor(xy.min(axis=0) / RES) * RES
    x1, y1 = np.ceil(xy.max(axis=0) / RES) * RES
    print(f"AOI bounding box (EPSG:32633): {x0:.0f} {y0:.0f} {x1:.0f} {y1:.0f}")

    # ---------------------------------------------------------------- grids (10 m, UTM 33N)
    with rasterio.open(a.landwater) as s:
        win = from_bounds(x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD, s.transform).round_offsets().round_lengths()
        lw = s.read(1, window=win, boundless=True, fill_value=0)
        T = s.window_transform(win)
    with rasterio.open(a.sdb) as s:
        sdb = s.read(1, window=from_bounds(*rasterio.transform.array_bounds(*lw.shape, T), s.transform),
                     boundless=True, fill_value=s.nodata).astype(float)
        sdb[sdb == s.nodata] = np.nan
    nr, nc = lw.shape
    lab, _ = ndimage.label(lw == 1)
    far = np.unravel_index(np.argmax(np.where(lw == 1, ndimage.distance_transform_edt(lw != 0), -1)), lw.shape)
    sea = lab == lab[far]                                   # open sea (water farthest from land), not the lagoon
    dist = ndimage.distance_transform_edt(lw != 0) * abs(T.a)
    X, Y = np.meshgrid(T.c + (np.arange(nc) + 0.5) * T.a, T.f + (np.arange(nr) + 0.5) * T.e)

    # ---------------------------------------------------------------- ICESat-2 ATL24
    d = pd.concat([pd.read_csv(f) for f in a.atl24], ignore_index=True)
    d["x"], d["y"] = Transformer.from_crs(4326, 32633, always_xy=True).transform(d.lon.values, d.lat.values)
    rr, cc = rasterio.transform.rowcol(T, d.x.values, d.y.values)
    rr, cc = np.asarray(rr), np.asarray(cc)
    ok = (rr >= 0) & (rr < nr) & (cc >= 0) & (cc < nc)
    d, rr, cc = d[ok].copy(), rr[ok], cc[ok]
    d["sea"], d["dist"] = sea[rr, cc], dist[rr, cc]
    d = d[d.sea & (d.x > JETTY_X)]                         # open sea east of the Lido inlet jetty
    off = d[(d.dist > 1000) & (d.dist < 4000)].groupby("traccia").H_Genova1942.agg(["count", "median"])
    good = off[(off["count"] >= 10) & (off["median"] < -4)].index
    g = d[d.traccia.isin(good) & ~((d.dist > 700) & (d.H_Genova1942 > -2.5)) & (d.dist <= ICESAT_MAX_D)].copy()
    fit = g if a.fit_on is None else g[g["set"] == a.fit_on]
    print(f"ICESat-2: {d.traccia.nunique()} tracks over the sea, {len(good)} see the seabed offshore; "
          f"{len(fit)} points used")

    # ---------------------------------------------------------------- backbone
    p, _ = curve_fit(dean, fit.dist, fit.H_Genova1942, p0=[0.15, 0.55, 0.5], maxfev=20000)
    print(f"ICESat-2 profile: h = {p[2]:.2f} - {p[0]:.4f} * d^{p[1]:.3f}")
    P = dean(np.maximum(dist, 1.0), *p)
    B = P.copy()
    if a.emodnet:
        with rasterio.open(a.emodnet) as s:
            e = s.read(1).astype(float)
            nod = s.nodata if s.nodata is not None else 9999
            e[e == nod] = np.nan
            E = np.full((nr, nc), np.nan)
            reproject(e, E, src_transform=s.transform, src_crs=s.crs or "EPSG:4326", src_nodata=np.nan,
                      dst_transform=T, dst_crs="EPSG:32633", dst_nodata=np.nan, resampling=Resampling.bilinear)
        fr, fc = rasterio.transform.rowcol(T, fit.x.values, fit.y.values)
        Ef = E[np.asarray(fr), np.asarray(fc)]
        m = (fit.dist.to_numpy() >= 400) & np.isfinite(Ef)
        offset = np.median(fit.H_Genova1942.to_numpy()[m] - Ef[m])
        print(f"EMODnet (MSL) -> Genova 1942/ICESat-2 offset: {offset:+.2f} m (from {m.sum()} points, 400-1500 m)")
        E = E + offset
        we = ramp(dist, D_P, D_E)
        B = np.where(np.isfinite(E), (1 - we) * P + we * E, P)

    # ---------------------------------------------------------------- SDB anomaly
    A = np.zeros_like(P)
    if not a.no_sdb:
        coast = sea & (X >= SEAM)                            # west of the seam: other S2 tile, not used
        dbin = (dist // 50).astype(int)
        m = coast & np.isfinite(sdb)
        med = pd.Series(sdb[m]).groupby(dbin[m]).median()
        A[coast] = sdb[coast] - med.reindex(dbin[coast].ravel()).to_numpy()
        A = np.clip(ndimage.median_filter(np.where(np.isfinite(A), A, 0.0), size=3), -1.5, 1.5)
    ws = 1 - ramp(dist, W0, W1)

    # ---------------------------------------------------------------- ICESat-2 residuals from the backbone
    fr, fc = rasterio.transform.rowcol(T, fit.x.values, fit.y.values)
    res = fit.H_Genova1942.to_numpy() - (B + ws * A)[np.asarray(fr), np.asarray(fc)]
    fx, fy = fit.x.to_numpy(), fit.y.to_numpy()
    tree = cKDTree(np.c_[fx, fy])
    pts = np.c_[X[sea], Y[sea]]
    num, den = np.zeros(len(pts)), np.zeros(len(pts))
    for i, nb in enumerate(tree.query_ball_point(pts, 3 * SIGMA)):
        if nb:
            wgt = np.exp(-0.5 * (np.hypot(fx[nb] - pts[i, 0], fy[nb] - pts[i, 1]) / SIGMA) ** 2)
            num[i], den[i] = (wgt * res[nb]).sum(), wgt.sum()
    R = np.zeros_like(P)
    R[sea] = np.clip(num / (den + K), -R_MAX, R_MAX)
    v = 1 - ramp(dist, R0, ICESAT_MAX_D)

    # near the shore ICESat-2 still contains surface returns: its corrections are used only where
    # the SDB detail is not
    Z = np.where(sea, np.minimum(B + ws * A + (1 - ws) * v * R, 0.0), np.nan)

    # ---------------------------------------------------------------- write the AOI
    ra, ca = rasterio.transform.rowcol(T, x0 + RES / 2, y1 - RES / 2)
    ny, nx = int(round((y1 - y0) / RES)), int(round((x1 - x0) / RES))
    Ta = rasterio.transform.from_origin(x0, y1, RES, RES)
    outside = geometry_mask([aoi], out_shape=(ny, nx), transform=Ta)     # True outside the polygon
    Zc = np.where(outside, np.nan, Z[ra:ra + ny, ca:ca + nx])
    prof = dict(driver="GTiff", height=ny, width=nx, count=1, dtype="float32", crs="EPSG:32633",
                transform=Ta, nodata=-9999, compress="deflate")
    with rasterio.open(a.out, "w", **prof) as o:
        o.write(np.where(np.isfinite(Zc), Zc, -9999).astype("float32"), 1)
        o.set_band_description(1, "seabed elevation, m Genova 1942")
    dmax = np.nanmax(np.where(np.isfinite(Zc), dist[ra:ra + ny, ca:ca + nx], np.nan))
    print(f"Written {a.out}: {np.isfinite(Zc).sum()} sea cells, min {np.nanmin(Zc):.2f} m, "
          f"median {np.nanmedian(Zc):.2f} m, up to {dmax:.0f} m from shore")

    # ---------------------------------------------------------------- check against ICESat-2
    test = g if a.fit_on is None else g[g["set"] != a.fit_on]
    tr_, tc_ = rasterio.transform.rowcol(T, test.x.values, test.y.values)
    zt = Z[np.asarray(tr_), np.asarray(tc_)]
    inA = ~geometry_mask([aoi], out_shape=(nr, nc), transform=T)[np.asarray(tr_), np.asarray(tc_)]
    for name, msk in [("window", np.ones(len(test), bool)), ("AOI", inA)]:
        err = (zt - test.H_Genova1942.to_numpy())[msk]
        err = err[np.isfinite(err)]
        if len(err):
            print(f"Check vs {'independent' if a.fit_on else 'all'} ICESat-2 points within {ICESAT_MAX_D} m of the "
                  f"shore ({name}, n={len(err)}): bias {np.median(err):+.2f} m, RMSE {np.sqrt(np.mean(err ** 2)):.2f} m")


if __name__ == "__main__":
    main()
