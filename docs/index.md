# Coastal Hazards Lab – Cavallino-Treporti

Practical exercise for the courses *Rischi e Processi Costieri* / *Coastal Hazards and Processes*
(Ca' Foscari University of Venice).

In this lab you model what happens to a real beach during a storm: you pick a storm that hit the
Venetian coast, reconstruct how high the water reached on the beach profiles measured by students
with GNSS-RTK in May 2026, and, if you aim higher, project the same storm into the future with the
IPCC sea-level projections and simulate the beach erosion with XBeach.

```{admonition} Start here
:class: tip
Read **{doc}`assignment`**: it explains what to do, the three levels of the work
(runup → sea-level rise → XBeach), what to hand in and how it is graded. The other pages are the
tutorials for each step.
```

All elevations in this lab are expressed in the Italian national height system
**Genova 1942**. Converting every dataset to that system is part of the exercise.

```{note}
The data you need are **not** stored in this repository. A few base datasets are shared
in a Google Drive folder (see {doc}`getting-started/base-data`); everything else is
downloaded by you from the original sources, following the tutorials in the *Data* section.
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
modelling/xbeach-qbeach
modelling/runup
modelling/slr-scenario
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/deliverables
reference/scripts
reference/sources
```
