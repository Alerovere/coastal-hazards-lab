// =====================================================================================
// Sentinel-2 L2A multi-year composite for satellite-derived bathymetry (Bathymetrix-AI)
// Coast from the Lido inlet to Jesolo (Venice, Italy) - Google Earth Engine Code Editor
// -------------------------------------------------------------------------------------
// Outputs (Google Drive, folder DRIVE_FOLDER):
//   1. 12-band Float32 GeoTIFF, surface reflectance 0-1, NoData -9999, UTM 33N, 10 m
//      band order: B1 B2 B3 B4 B5 B6 B7 B8 B8A B9 B11 B12
//   2. ValidCount: number of valid observations per pixel
//   3. CSV with the statistics of every image (kept / discarded), to tune the thresholds
//   4. The AOI as GeoJSON
//
// HOW TO USE
//   1. Create the folder DRIVE_FOLDER in My Drive.
//   2. Run. Console: images per relative orbit, images kept, chart of B8/B5 over water.
//      If the Console reports 'User memory limit exceeded', set SHOW_CHART = false: the
//      exports run on the batch servers, which have higher memory limits.
//      Optionally set ORBIT to the orbit with most images and run again.
//   3. Tasks tab > RUN on each export.
//   The AOI can be redrawn with the drawing tools of the Code Editor: replace the
//   coordinates below.
// =====================================================================================


// ---------------------------------- SETTINGS -----------------------------------------
var roi = ee.Geometry.Polygon([[      // ~27 x 9 km: ~2 km onshore, ~7 km offshore
  [12.389, 45.431],                   // Lido / Punta Sabbioni, lagoon side
  [12.440, 45.359],                   // Lido inlet, offshore
  [12.775, 45.479],                   // Jesolo - Piave mouth, offshore
  [12.724, 45.551]]]);                // Jesolo - Piave mouth, landward
// Vertices in COUNTER-CLOCKWISE order, as required by GeoJSON (RFC 7946) and by the NASA
// search (CMR) used to find ICESat-2 data. Keep this order if you redraw the AOI.

var YEARS  = [2020, 2026];   // first and last year (inclusive)
var MONTHS = [6, 9];         // June to September (inclusive)
var ORBIT  = null;           // null = all; or the relative orbit with most images

var CS_THRESHOLD   = 0.65;   // Cloud Score+: 0.50 permissive ... 0.65 strict
var PIXEL_MAX_SWIR = 0.02;   // water pixel with B11 > threshold -> masked (glint, whitecaps)
var SCENE_MAX_NIR  = 0.03;   // median B8 over water > threshold -> image dropped (glint/haze)
var SCENE_MAX_B5   = 0.04;   // median B5 over water > threshold -> image dropped (turbidity)
var MIN_WATER_FRAC = 0.6;    // less than this fraction of water visible -> image dropped
var MAX_TILE_CLOUD = 50;     // tile pre-filter (%): fewer images to process
var STATS_SCALE    = 300;    // m: resolution of the per-image statistics (coarse = light)
var SHOW_CHART     = true;   // false if the Console still reports memory errors

var PERCENTILE = 30;         // 30 = favours the clearest images (50 = median)
var MIN_VALID  = 5;          // minimum valid observations per pixel (0 = off)

var CRS = 'EPSG:32633';      // WGS 84 / UTM 33N
var SCALE = 10;
var DRIVE_FOLDER = 'GEE_Bathymetry_Inputs';
// -------------------------------------------------------------------------------------


var BANDS = ['B1','B2','B3','B4','B5','B6','B7','B8','B8A','B9','B11','B12'];
var TAG = 'LidoJesolo_' + YEARS[0] + '-' + YEARS[1] + '_M' + MONTHS[0] + '-' + MONTHS[1] +
          '_P' + PERCENTILE + (ORBIT ? '_R' + ORBIT : '');


// 1. Sentinel-2 L2A + Cloud Score+
var s2 = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
  .filterBounds(roi)
  .filterDate(YEARS[0] + '-01-01', (YEARS[1] + 1) + '-01-01')
  .filter(ee.Filter.calendarRange(MONTHS[0], MONTHS[1], 'month'))
  .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', MAX_TILE_CLOUD));
print('Images per relative orbit:', s2.aggregate_histogram('SENSING_ORBIT_NUMBER'));
if (ORBIT) { s2 = s2.filter(ee.Filter.eq('SENSING_ORBIT_NUMBER', ORBIT)); }

var csPlus = ee.ImageCollection('GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED');
var water = ee.ImageCollection('COPERNICUS/DEM/GLO30').filterBounds(roi)
              .select('WBM').mosaic().gt(0).rename('water');   // sea, lagoons, rivers

var col = s2.linkCollection(csPlus, ['cs_cdf']).map(function (img) {
  var out = img.select(BANDS).updateMask(img.select('cs_cdf').gte(CS_THRESHOLD))
               .divide(10000).toFloat();
  out = out.updateMask(water.and(out.select('B11').gt(PIXEL_MAX_SWIR)).not());   // glint

  // 2. Water statistics per image (coarse = light).
  //    'wf' = water pixels inside the tile footprint, for the visible fraction.
  var wf = water.selfMask().clip(img.geometry()).rename('wf');
  var st = out.select(['B8', 'B5']).updateMask(water).addBands(wf).reduceRegion({
    reducer: ee.Reducer.median().combine(ee.Reducer.count(), '', true),
    geometry: roi, scale: STATS_SCALE, maxPixels: 1e9, bestEffort: true, tileScale: 16});
  var frac = ee.Number(st.get('B8_count')).divide(ee.Number(st.get('wf_count')).max(1));
  var nir = st.get('B8_median'), b5 = st.get('B5_median');
  var ok = frac.gte(MIN_WATER_FRAC)
    .and(ee.Number(ee.Algorithms.If(nir, nir, 99)).lte(SCENE_MAX_NIR))
    .and(ee.Number(ee.Algorithms.If(b5, b5, 99)).lte(SCENE_MAX_B5));
  return out.set({
    date: ee.Date(img.get('system:time_start')).format('YYYY-MM-dd'),
    tile: img.get('MGRS_TILE'),
    water_frac: frac, water_nir: nir, water_b5: b5, kept: ok});
});

// 3. Filter. The AOI spans two MGRS tiles: in their ~10 km overlap the same date enters
//    twice, with practically identical values. The effect on the percentile is
//    negligible; ValidCount is higher there.
var kept = col.filter(ee.Filter.eq('kept', 1));

var table = ee.FeatureCollection(col.map(function (img) {
  return ee.Feature(null, img.toDictionary(['date', 'tile', 'kept',
                                            'water_frac', 'water_nir', 'water_b5']));
}));

print('Images (tile x date) to screen:', s2.size());
if (SHOW_CHART) {
  print('Images kept:', kept.size());
  print(ui.Chart.feature.byFeature(table.filter(ee.Filter.notNull(['water_nir'])),
                                   'date', ['water_nir', 'water_b5'])
    .setChartType('LineChart')
    .setOptions({title: 'Median B8 and B5 over water (thresholds ' + SCENE_MAX_NIR + ' / ' +
                 SCENE_MAX_B5 + ')', pointSize: 3, lineWidth: 0,
                 hAxis: {title: 'date'}, vAxis: {title: 'reflectance'}}));
}


// 4. Composite and count
var composite = kept.reduce(ee.Reducer.percentile([PERCENTILE])).rename(BANDS).toFloat();
var validCount = kept.select('B2').count().rename('valid_count').toInt16();
if (MIN_VALID > 0) { composite = composite.updateMask(validCount.gte(MIN_VALID)); }
composite = composite.clip(roi);


// 5. Map
Map.centerObject(roi, 11);
Map.addLayer(composite, {bands: ['B4','B3','B2'], min: 0, max: 0.15, gamma: 1.3},
             'Composite ' + TAG);
Map.addLayer(composite.select('B2'), {min: 0.02, max: 0.10,
             palette: ['000004','3b0f70','8c2981','de4968','fe9f6d','fcfdbf']}, 'B2', false);
Map.addLayer(validCount.clip(roi), {min: 0, max: 30,
             palette: ['d7191c','fdae61','ffffbf','a6d96a','1a9641']}, 'Valid observations', false);
Map.addLayer(ee.Image().paint(ee.FeatureCollection([ee.Feature(roi)]), 0, 2),
             {palette: ['ff00ff']}, 'AOI');


// 6. Export (Tasks > RUN)
Export.image.toDrive({
  image: composite.unmask(-9999).toFloat(),
  description: 'S2_' + TAG + '_12band_Float32',
  folder: DRIVE_FOLDER, region: roi, scale: SCALE, crs: CRS, maxPixels: 1e13,
  formatOptions: {cloudOptimized: true, noData: -9999}
});
Export.image.toDrive({
  image: validCount.clip(roi).unmask(0).toInt16(),
  description: 'S2_' + TAG + '_ValidCount',
  folder: DRIVE_FOLDER, region: roi, scale: SCALE, crs: CRS, maxPixels: 1e13
});
Export.table.toDrive({   // AOI as GeoJSON (geographic WGS84, EPSG:4326)
  collection: ee.FeatureCollection([ee.Feature(roi, {name: 'AOI_' + TAG})]),
  description: 'AOI_' + TAG, folder: DRIVE_FOLDER, fileFormat: 'GeoJSON'
});
Export.table.toDrive({
  collection: table, description: 'S2_' + TAG + '_dates', folder: DRIVE_FOLDER,
  fileFormat: 'CSV', selectors: ['date', 'tile', 'kept', 'water_frac', 'water_nir', 'water_b5']
});
