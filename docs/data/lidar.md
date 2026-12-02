# LiDAR topography (onshore)

```{admonition} At a glance
:class: note
**Step 7** · Level 1 (and Level 3) · MASE portal and QGIS

**You need:** the AOI `AOI_model_Cavallino.geojson`

**You get:** `dtm_AOI_G42_UTM33_2m.tif`, the LiDAR of the model area
```

The topography of the beach, the dunes and the back-barrier comes from the airborne
LiDAR surveys of the Italian Ministry of Environment (*Piano Straordinario di
Telerilevamento Ambientale*, PST-A), freely available under a CC BY 4.0 licence. You use it for the inundation maps (Level 1 and 2)
and, in Level 3, for the onshore part of the XBeach grid.

## What you get

| Property | Value |
|---|---|
| Products | DTM (bare ground), DSM first and last pulse, intensity |
| Resolution | 1 m or 2 m (the Veneto coast is available at 2 m) |
| Tiles | 2 × 2 km, named e.g. `veneto_140_C45421244_0202_DTM.tiff` |
| Horizontal CRS (download) | WGS84 geographic, EPSG:4326 |
| Heights | **Orthometric, Genova 1942** (geoid ITALGEO2005), m |
| Survey | Veneto coastline surveys of the PST-A programme (check the metadata file of your tiles for the product year) |
| Vertical accuracy | about ±20 cm (1σ) according to the PST-A technical specifications |

Use the **DTM**: buildings and vegetation have been removed, and the water flows on the ground.

```{note}
The LiDAR is older than the GNSS profiles of May 2026, and the beach has changed since then.
The runup is computed on the GNSS profiles and mapped on the LiDAR; in Level 3 the LiDAR (with
the bathymetry) builds the XBeach grid. Comparing the two surveys is part of the exercise (see
{doc}`../modelling/inundation-maps`).
```

## Download from the MASE portal

1. Open the portal of the *Sistema Informativo del Mare e dell'Ambiente*:
   <https://sim.mase.gov.it/portalediaccesso/mappe/#/viewer/new>.
2. Zoom to Cavallino-Treporti, between the Lido inlet and Ca' Savio.
3. In the layer catalogue, look for the **LiDAR** products of the Veneto region and activate
   the **DTM 2 × 2 m** layer and its tile index (*quadro d'unione*).
4. Select **all the tiles that cover the land of the model area** (`04_AOI/AOI_model_Cavallino.geojson`:
   compare it with the tile index) and request the download. Four tiles are needed:
   `C45421242`, `C45421244`, `C45441244` and `C45441246`. The tile name is the south-west corner
   in decimal degrees (`C4542 1244` = 45.42° N, 12.44° E). The rest of the AOI is sea: no LiDAR
   there.
5. The download is a ZIP with the GeoTIFF tiles, a `metadati` folder and the selected tile index.

A video guide (in Italian) shows the procedure step by step:
<https://www.youtube.com/watch?v=wkK1ZJOHpaA>.

## Prepare the DTM

In QGIS, with the project CRS set to EPSG:32633:

1. **Merge** the tiles: *Raster → Miscellaneous → Merge*, with *Input pixel value to treat as
   nodata* = `-9999` and *Assign specified nodata value to output* = `-9999`. Areas without
   LiDAR returns (water, wet sand) are no-data, so the LiDAR stops roughly at the waterline.
2. **Reproject** to UTM 33N: *Raster → Projections → Warp (Reproject)*, target CRS
   **EPSG:32633**, resampling *bilinear*, output resolution **2 m**, *Georeferenced extents of
   output file* calculated from the **AOI layer**.
3. **Clip to the AOI**: *Raster → Extraction → Clip Raster by Mask Layer*, mask = AOI (the AOI is
   a rotated rectangle: the warp in step 2 cuts only to its bounding box).
4. Save as `dtm_AOI_G42_UTM33_2m.tif`. This is the DTM for the inundation maps; for XBeach it is
   merged with the bathymetry ({doc}`../modelling/topobathy-merge`).

Heights are already in Genova 1942: **do not apply any vertical correction**.

Open it and check that the land of the AOI is covered: holes in the beach, the dunes or the area
behind them mean that a tile is missing. With the four tiles above, 98% of the land of the AOI is
covered; only a small area at the northern corner, far from the beach, has no LiDAR.

## Check it

Load your GNSS profiles (already converted to Genova 1942, see
{doc}`../fundamentals/vertical-datums`) and do Exercise 2 of that page: sample the DTM at
your points (*Processing → Sample raster values*) and look at the differences, first on hard
surfaces, then on the beach.
