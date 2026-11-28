# Sphinx configuration for the Coastal Hazards Lab documentation
project = "Coastal Hazards Lab – Cavallino-Treporti"
author = "Alessio Rovere, Ca' Foscari University of Venice"
copyright = "2026, Alessio Rovere"
release = "2026-27"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "colon_fence",
    "dollarmath",
    "deflist",
]
myst_heading_anchors = 3

source_suffix = {".md": "markdown"}
master_doc = "index"
exclude_patterns = ["_build"]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_title = "Coastal Hazards Lab"
html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
}
