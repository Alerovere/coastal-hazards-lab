"""Merge several elevation rasters into one grid for XBeach.

Rasters are listed in order of PRIORITY: where they overlap, the first one wins.
All inputs must already be in the same vertical datum (Genova 1942). They are reprojected
to a common grid in UTM 33N (EPSG:32633) with bilinear resampling.

Example
-------
python merge_dem.py --inputs lidar_DTM_G42.tif sdb_G42.tif --res 2 --out dem_G42_UTM33.tif

Cells left empty (e.g. the gap at the shoreline between LiDAR and bathymetry) are reported:
fill them afterwards, for example with QGIS "Fill nodata".
"""
import argparse

import numpy as np
import rasterio
from rasterio.warp import Resampling, reproject, transform_bounds
from rasterio.transform import from_origin

DST_CRS = "EPSG:32633"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inputs", nargs="+", required=True, help="rasters, highest priority first")
    p.add_argument("--res", type=float, default=2.0, help="output cell size, m")
    p.add_argument("--bounds", nargs=4, type=float, metavar=("XMIN", "YMIN", "XMAX", "YMAX"),
                   help="output extent in UTM 33N (default: union of the inputs)")
    p.add_argument("--out", default="dem_G42_UTM33.tif")
    a = p.parse_args()

    if a.bounds:
        xmin, ymin, xmax, ymax = a.bounds
    else:
        bb = []
        for f in a.inputs:
            with rasterio.open(f) as src:
                bb.append(transform_bounds(src.crs, DST_CRS, *src.bounds))
        bb = np.array(bb)
        xmin, ymin = bb[:, 0].min(), bb[:, 1].min()
        xmax, ymax = bb[:, 2].max(), bb[:, 3].max()

    width = int(np.ceil((xmax - xmin) / a.res))
    height = int(np.ceil((ymax - ymin) / a.res))
    transform = from_origin(xmin, ymax, a.res, a.res)
    out = np.full((height, width), np.nan, dtype="float32")

    for f in a.inputs:
        with rasterio.open(f) as src:
            tmp = np.full((height, width), np.nan, dtype="float32")
            reproject(source=rasterio.band(src, 1), destination=tmp,
                      src_nodata=src.nodata, dst_nodata=np.nan,
                      dst_transform=transform, dst_crs=DST_CRS, resampling=Resampling.bilinear)
            fill = np.isnan(out) & ~np.isnan(tmp)
            out[fill] = tmp[fill]
            print(f"{f}: filled {fill.sum()} cells")

    print(f"Empty cells left: {np.isnan(out).sum()} of {out.size}")
    profile = dict(driver="GTiff", height=height, width=width, count=1, dtype="float32",
                   crs=DST_CRS, transform=transform, nodata=-9999.0, compress="deflate")
    with rasterio.open(a.out, "w", **profile) as dst:
        dst.write(np.where(np.isnan(out), -9999.0, out).astype("float32"), 1)
    print(f"Saved {a.out} ({width} x {height} cells, {a.res} m)")


if __name__ == "__main__":
    main()
