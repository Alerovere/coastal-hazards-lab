"""Merge the LiDAR DTM and the bathymetry into one topo-bathymetric surface for XBeach.

What the script does, step by step (the same steps as the QGIS tutorial):

1. builds a grid of RES metres over the model area (AOI) in UTM 33N (EPSG:32633);
2. puts the LiDAR tiles on that grid (bilinear), exactly as downloaded from the MASE portal
   (EPSG:4326, no data = -9999, heights already in Genova 1942);
3. puts the bathymetry on the same grid (band 1 of bathy_AOI_G42_UTM33_10m.tif, Genova 1942);
4. merges them: LiDAR where it exists (land, dry beach), bathymetry elsewhere (sea);
5. fills the gap between the two (wet beach, swash zone) by interpolation, up to MAX_GAP metres;
6. smooths a narrow band around the filled cells, so that there are no steps at the junction;
7. sets the cells outside the AOI to no data and writes:
     <out>.tif          the merged surface, m Genova 1942 (positive up, negative below the datum)
     <out>_section.png  a cross-shore section through the middle of the AOI
     <out>_source.tif   only with --source: where each value comes from (1 LiDAR, 2 bathymetry,
                        3 interpolated)

Example
-------
python merge_dem.py --aoi AOI_model_Cavallino.geojson \
    --lidar veneto_140_C45421242_0202_DTM.tiff veneto_140_C45421244_0202_DTM.tiff \
            veneto_140_C45441244_0202_DTM.tiff veneto_140_C45441246_0202_DTM.tiff \
    --bathy bathy_AOI_G42_UTM33_10m.tif --res 5 --out topobathy_AOI_G42_UTM33_5m

Both inputs must be in the same height system (Genova 1942): the script does not change heights.
"""
import argparse
import json

import numpy as np
import rasterio
from rasterio.features import geometry_mask
from rasterio.fill import fillnodata
from rasterio.warp import Resampling, reproject, transform_geom
from scipy import ndimage

DST_CRS = "EPSG:32633"


def load_aoi(path):
    gj = json.load(open(path))
    name = gj.get("crs", {}).get("properties", {}).get("name", "EPSG:4326")
    src = "EPSG:4326" if ("CRS84" in name or "4326" in name) else name
    return transform_geom(src, DST_CRS, gj["features"][0]["geometry"])


def to_grid(path, shape, transform, band=1, resampling=Resampling.bilinear):
    """Read one raster and resample it onto the output grid (NaN where there is no data)."""
    out = np.full(shape, np.nan, dtype="float32")
    with rasterio.open(path) as src:
        reproject(source=rasterio.band(src, band), destination=out, src_nodata=src.nodata,
                  dst_nodata=np.nan, dst_transform=transform, dst_crs=DST_CRS, resampling=resampling)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--aoi", required=True, help="model area polygon (GeoJSON)")
    p.add_argument("--lidar", nargs="+", required=True, help="LiDAR DTM tiles (GeoTIFF, Genova 1942)")
    p.add_argument("--bathy", required=True, help="bathymetry (GeoTIFF, band 1, Genova 1942)")
    p.add_argument("--res", type=float, default=5.0, help="cell size of the output, m (default 5)")
    p.add_argument("--max-gap", type=float, default=300.0,
                   help="largest distance (m) over which empty cells are interpolated (default 300)")
    p.add_argument("--smooth", type=float, default=1.0,
                   help="sigma (in cells) of the smoothing of the junction; 0 = no smoothing (default 1)")
    p.add_argument("--out", default="topobathy_AOI_G42_UTM33", help="output name, without extension")
    p.add_argument("--source", action="store_true", help="also write <out>_source.tif")
    p.add_argument("--no-figure", action="store_true", help="do not draw the cross-shore section")
    a = p.parse_args()

    # 1. grid over the AOI -------------------------------------------------------------------
    aoi = load_aoi(a.aoi)
    xy = np.array(aoi["coordinates"][0])
    x0, y0 = np.floor(xy.min(axis=0) / a.res) * a.res
    x1, y1 = np.ceil(xy.max(axis=0) / a.res) * a.res
    nx, ny = int(round((x1 - x0) / a.res)), int(round((y1 - y0) / a.res))
    T = rasterio.transform.from_origin(x0, y1, a.res, a.res)
    inside = ~geometry_mask([aoi], out_shape=(ny, nx), transform=T)
    print(f"Grid: {nx} x {ny} cells of {a.res:g} m, {inside.sum()} inside the AOI")

    # 2. LiDAR -----------------------------------------------------------------------------------
    rs = Resampling.average if a.res > 2 else Resampling.bilinear      # the LiDAR is 2 m
    lidar = np.full((ny, nx), np.nan, dtype="float32")
    for f in a.lidar:
        tile = to_grid(f, (ny, nx), T, resampling=rs)
        new = np.isnan(lidar) & np.isfinite(tile)
        lidar[new] = tile[new]
    lidar[~inside] = np.nan
    print(f"LiDAR:      {np.isfinite(lidar).sum():8d} cells, {np.nanmin(lidar):6.2f} to {np.nanmax(lidar):5.2f} m")

    # 3. bathymetry ------------------------------------------------------------------------------
    bathy = to_grid(a.bathy, (ny, nx), T, band=1, resampling=Resampling.bilinear)
    bathy[~inside] = np.nan
    print(f"Bathymetry: {np.isfinite(bathy).sum():8d} cells, {np.nanmin(bathy):6.2f} to {np.nanmax(bathy):5.2f} m")
    both = np.isfinite(lidar) & np.isfinite(bathy)
    if both.any():
        d = lidar[both] - bathy[both]
        print(f"Overlap:    {both.sum():8d} cells, LiDAR - bathymetry median {np.median(d):+.2f} m "
              f"(the LiDAR is kept)")

    # 4. merge: LiDAR first, bathymetry where there is no LiDAR -----------------------------------
    z = np.where(np.isfinite(lidar), lidar, bathy)
    source = np.where(np.isfinite(lidar), 1, np.where(np.isfinite(bathy), 2, 0)).astype("uint8")

    # 5. fill the gap ----------------------------------------------------------------------------
    gap = inside & np.isnan(z)
    print(f"Empty cells inside the AOI before filling: {gap.sum()} ({gap.sum() * a.res ** 2 / 1e4:.1f} ha)")
    filled = fillnodata(np.where(np.isfinite(z), z, 0).astype("float32"), mask=np.isfinite(z).astype("uint8"),
                        max_search_distance=a.max_gap / a.res, smoothing_iterations=0)
    done = gap & np.isfinite(filled)
    z[done] = filled[done]
    source[done] = 3
    left = inside & np.isnan(z)
    print(f"Interpolated: {done.sum()} cells; still empty: {left.sum()} "
          f"(increase --max-gap if they are inside the model area)")

    # 6. smooth the junction ---------------------------------------------------------------------
    if a.smooth > 0 and done.any():
        band = ndimage.binary_dilation(done, iterations=3) & inside & np.isfinite(z)
        zs = ndimage.gaussian_filter(np.where(np.isfinite(z), z, 0), a.smooth)
        ws = ndimage.gaussian_filter(np.isfinite(z).astype(float), a.smooth)
        z[band] = (zs / np.maximum(ws, 1e-6))[band]

    # 7. write ---------------------------------------------------------------------------------
    z[~inside] = np.nan
    source[~inside] = 0
    prof = dict(driver="GTiff", height=ny, width=nx, count=1, crs=DST_CRS, transform=T, compress="deflate")
    with rasterio.open(f"{a.out}.tif", "w", dtype="float32", nodata=-9999.0, **prof) as o:
        o.write(np.where(np.isfinite(z), z, -9999.0).astype("float32"), 1)
        o.set_band_description(1, "elevation, m Genova 1942")
    print(f"Saved {a.out}.tif")
    if a.source:
        with rasterio.open(f"{a.out}_source.tif", "w", dtype="uint8", nodata=0, **prof) as o:
            o.write(source, 1)
            o.set_band_description(1, "1 LiDAR, 2 bathymetry, 3 interpolated")
        print(f"Saved {a.out}_source.tif")

    # cross-shore section through the middle of the AOI (along its longest side) ----------------
    if not a.no_figure:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        c = xy[:4]
        sides = [np.hypot(*(c[(i + 1) % 4] - c[i])) for i in range(4)]
        i = int(np.argmax(sides))                                    # cross-shore = longest side
        start = (c[i] + c[(i + 3) % 4]) / 2                         # middle of the short side
        u = (c[(i + 1) % 4] - c[i]) / sides[i]
        dist = np.arange(0, sides[i], a.res)
        xs, ys = start[0] + u[0] * dist, start[1] + u[1] * dist
        r, cc = rasterio.transform.rowcol(T, xs, ys)
        r, cc = np.clip(np.asarray(r), 0, ny - 1), np.clip(np.asarray(cc), 0, nx - 1)
        zz, ss = z[r, cc], source[r, cc]
        if np.nanmean(zz[:len(zz) // 4]) < np.nanmean(zz[-len(zz) // 4:]):   # make it start on land
            zz, ss = zz[::-1], ss[::-1]
        fig, ax = plt.subplots(figsize=(10, 4))
        for code, col, lab in [(1, "tab:brown", "LiDAR"), (2, "tab:blue", "bathymetry"), (3, "tab:red", "interpolated")]:
            ax.plot(np.where(ss == code, dist, np.nan), np.where(ss == code, zz, np.nan), ".", ms=2, color=col, label=lab)
        ax.axhline(0, color="0.5", lw=0.8)
        ax.set(xlabel="distance along the section, from land (m)", ylabel="m Genova 1942",
               title="Cross-shore section through the middle of the AOI")
        ax.legend(markerscale=5); ax.grid(alpha=0.3)
        fig.tight_layout(); fig.savefig(f"{a.out}_section.png", dpi=150)
        print(f"Saved {a.out}_section.png")


if __name__ == "__main__":
    main()
