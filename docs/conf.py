# Sphinx configuration for the Coastal Hazards Lab documentation
import pathlib
import shutil

project = "Coastal Hazards Lab – Cavallino-Treporti"
author = "Alessio Rovere, Ca' Foscari University of Venice"
copyright = "2026, Alessio Rovere"
release = "2026-27"

extensions = [
    "myst_nb",            # Markdown (MyST) pages and Jupyter notebooks
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "colon_fence",
    "dollarmath",
    "deflist",
]
myst_heading_anchors = 3

# Notebooks: shown as pages (text, code and saved outputs), never executed during the build.
# The originals stay in ../notebooks; they are copied here at every build (docs/notebooks/ is
# not tracked by git).
nb_execution_mode = "off"
_docs = pathlib.Path(__file__).parent
(_docs / "notebooks").mkdir(exist_ok=True)
for _nb in sorted((_docs.parent / "notebooks").glob("*.ipynb")):
    shutil.copy(_nb, _docs / "notebooks" / _nb.name)

master_doc = "index"
exclude_patterns = ["_build", "**.ipynb_checkpoints"]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_title = "Coastal Hazards Lab"
html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
}
