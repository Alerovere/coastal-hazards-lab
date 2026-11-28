# LiDAR topography (onshore)

*Level 3 (XBeach).*

The onshore part of the XBeach model (beach, dunes, back-barrier) comes from the airborne
LiDAR surveys of the Italian Ministry of Environment (*Piano Straordinario di
Telerilevamento Ambientale*, PST-A), freely available under a CC BY 4.0 licence.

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

Use the **DTM**: buildings and vegetation have been removed, and XBeach needs the ground.

```{note}
The LiDAR is older than the GNSS profiles of May 2026, and the beach has changed since then.
The LiDAR (with the bathymetry) builds the XBeach grid, while the GNSS profiles are used for
the empirical runup: comparing the two is part of the exercise (see
{doc}`../modelling/xbeach-qbeach`).
```

## Download from the MASE portal

1. Open the portal of the *Sistema Informativo del Mare e dell'Ambiente*:
   <https://sim.mase.gov.it/portalediaccesso/mappe/#/viewer/new>.
2. Zoom to Cavallino-Treporti, between the Lido inlet and Ca' Savio.
3. In the layer catalogue, look for the **LiDAR** products of the Veneto region and activate
   the **DTM 2 × 2 m** layer and its tile index (*quadro d'unione*).
4. Select the tiles that cover your profiles and the dunes behind them (for the 2026 profiles,
   tile `C45421244` and its neighbours) and request the download.
5. The download is a ZIP with the GeoTIFF tiles, a `metadati` folder and the selected tile index.

A video guide (in Italian) shows the procedure step by step:
<https://www.youtube.com/watch?v=wkK1ZJOHpaA>.

## Prepare the DTM in QGIS

1. **Merge** the tiles: *Raster → Miscellaneous → Merge*.
2. **Set no-data**: the tiles use `-9999` for no data. Areas without LiDAR returns (water,
   wet sand) are no-data, so the LiDAR stops roughly at the waterline.
3. **Reproject** to UTM 33N: *Raster → Projections → Warp (Reproject)*, target CRS
   **EPSG:32633**, resampling *bilinear*, output resolution 2 m.
4. Save as `lidar_DTM_G42_UTM33.tif`.

Heights are already in Genova 1942: **do not apply any vertical correction**.

## Check it

Load your GNSS profiles (already converted to Genova 1942, see
{doc}`../fundamentals/vertical-datums`) and do Exercise 2 of that page: sample the DTM at
your points (*Processing → Sample raster values*) and look at the differences, first on hard
surfaces, then on the beach.
