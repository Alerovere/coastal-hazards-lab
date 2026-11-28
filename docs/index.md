# Coastal Hazards Lab – Cavallino-Treporti

Practical exercise for the courses *Rischi e Processi Costieri* / *Coastal Hazards and Processes*
(Ca' Foscari University of Venice).

In this lab you model what happens to a real beach during a storm: you pick a storm that hit the
Venetian coast, reconstruct how high the water reached on the GNSS-RTK beach profiles measured in May 2026
by the students of the 2025–2026 Master's degree field laboratory, map the flooded area on the
LiDAR topography, and, if you aim higher, project the same storm into the future with the
IPCC sea-level projections and simulate the beach erosion with XBeach.

```{raw} html
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin=""></script>
<div id="aoi-map" style="height: 430px; width: 100%; margin: 0.5em 0 0.3em 0; border: 1px solid #ccc;"></div>
<script>
(function () {
  var osm = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19, attribution: "&copy; OpenStreetMap contributors"});
  var sat = L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", {
    maxZoom: 19, attribution: "Imagery &copy; Esri, Maxar, Earthstar Geographics"});
  var map = L.map("aoi-map", {layers: [osm], scrollWheelZoom: false});
  var aoi = L.polygon([[45.450087, 12.456772], [45.417389, 12.503617], [45.398192, 12.476591], [45.430879, 12.429747]], {color: "#d62728", weight: 3, fill: false})
    .bindTooltip("Model area (AOI): inundation maps and XBeach", {sticky: true}).addTo(map);
  L.control.layers({"OpenStreetMap": osm, "Satellite (Esri)": sat},
                   {"Model area (AOI)": aoi}).addTo(map);
  L.control.scale({imperial: false}).addTo(map);
  map.fitBounds(aoi.getBounds(), {padding: [10, 10]});
})();
</script>
<p style="font-size: 90%; color: #555;"><em>The model area (red, 3.0 km along the coast × 5.2 km
offshore, down to about −15 m): all GNSS beach profiles are inside it. All inundation maps are
computed and the XBeach model is run inside it. Use the layer button to switch to satellite imagery.</em></p>
```

```{admonition} Start here
:class: tip
Read **{doc}`assignment`**: it explains what to do, the three levels of the work
(runup and inundation map → sea-level rise → XBeach), what to hand in and how it is graded. The other pages are the
tutorials for each step.
```

All elevations in this lab are expressed in the Italian national height system
**Genova 1942**. Converting every dataset to that system is part of the exercise.

```{note}
The data you need are **not** stored in this repository. A few base datasets are shared
in a Google Drive folder (see {doc}`getting-started/base-data`); everything else is
downloaded by you from the original sources, following the tutorials in the *Data* section.
```

```{admonition} Acknowledgements
The GNSS-RTK beach profiles used in this lab were collected at Cavallino-Treporti on
5 May 2026 by the students of the 2025–2026 Master's degree field laboratory of Ca' Foscari
University of Venice. Thank you!
```

```{toctree}
:maxdepth: 1
:caption: The assignment

assignment
```

```{toctree}
:maxdepth: 2
:caption: Getting started

getting-started/overview
getting-started/software
getting-started/notebooks
getting-started/base-data
```

```{toctree}
:maxdepth: 2
:caption: Fundamentals

fundamentals/vertical-datums
```

```{toctree}
:maxdepth: 2
:caption: Data

data/lidar
data/bathymetry
data/waves
data/water-levels
data/sea-level-rise
```

```{toctree}
:maxdepth: 2
:caption: Modelling

modelling/event-selection
modelling/runup
modelling/inundation-maps
modelling/slr-scenario
modelling/topobathy-merge
modelling/xbeach-qbeach
```

```{toctree}
:maxdepth: 1
:caption: Notebooks

notebooks/01_waves_Copernicus_MedSea
notebooks/02_runup_transects
notebooks/03_merge_LiDAR_bathymetry
notebooks/ATL24_Lido_Jesolo_SlideRule
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/deliverables
reference/scripts
reference/sources
```
