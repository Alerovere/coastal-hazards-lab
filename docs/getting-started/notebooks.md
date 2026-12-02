# Running the notebooks in Google Colab

The notebooks of this lab (01 waves, 02 runup, 03 merge of LiDAR and bathymetry) run in
**Google Colab**: Python in your browser, on Google's computers, with nothing to install. You only
need a Google account (the university one is fine).

## 1. Prepare your working folder in Google Drive

The notebooks read their input files from, and write their results to, a folder of **your own**
Google Drive called `coastal_lab`.

1. Open <https://drive.google.com> and, in *My Drive*, create the folder **`coastal_lab`**
   (lower case, with the underscore).
2. Copy into it the files you need from the shared base-data folder (link on Moodle): for example
   `AOI_model_Cavallino.geojson` and `bathy_AOI_G42_UTM33_10m.tif`. Right-click → *Make a copy*,
   then move the copy into `coastal_lab`. Put there also the files you produce or download yourself
   (your `Gxx_G42.csv`, the tide-gauge CSV, the LiDAR tiles…).

```{important}
Do not work inside the shared folder and do not use a *shortcut* to it: it is read-only for you,
so the notebooks cannot save their results there.
```

## 2. Open a notebook and save your own copy

**The quick way.** Each tutorial page has a link *Open notebook … in Colab*:

| Notebook | Page with the link |
|---|---|
| 01 – Offshore waves | {doc}`../data/waves` |
| 02 – Runup on the transects | {doc}`../modelling/runup` |
| 03 – Merging LiDAR and bathymetry | {doc}`../modelling/topobathy-merge` |

1. Click the link: Colab opens the notebook directly from the course repository on GitHub.
2. **Immediately** choose *File → Save a copy in Drive*. The copy goes into the folder
   *Colab Notebooks* of your Drive and opens in a new tab: work in that tab. Without this step
   your changes are lost when you close the page.
3. Next time, open your copy from Drive (*Colab Notebooks*) or from
   <https://colab.research.google.com> → *Open notebook* → *Google Drive*.

**Other ways.**

- In Colab: *File → Open notebook → GitHub*, type `Alerovere/coastal-hazards-lab`, press
  Enter and choose the notebook from the list.
- From GitHub: open the notebook in the folder `notebooks/` of the repository, press the
  *Download raw file* button, then in Colab *File → Upload notebook*.

You can read every notebook, without running it, in the *Notebooks* section of this site.

## 3. Run it

1. Read the first cells: they list the input files and the outputs.
2. Edit **only the cells marked ✏️**: file names, dates, the name of your group. Many settings are forms on
   the right of the cell; the code updates by itself.
3. Run the cells **in order**, one at a time, with ▶ or *Shift + Enter*: read the output and the
   figures before going on. *Runtime → Run all* runs everything in one go, once you know it works.
4. When a cell mounts Google Drive, a window asks you to allow access: choose your account and
   accept. The notebook then sees your Drive under `/content/drive/MyDrive/`.
5. The results are written to `My Drive/coastal_lab` (notebook 02 also makes a ZIP): they stay
   there after Colab is closed.

```{admonition} Example – the first run of notebook 02
:class: tip
1. *Open in Colab* → *File → Save a copy in Drive*.
2. Section 2: write the name of your Moodle group (only for the output folder), the profile
   files you want to model (one, e.g. `G04_G42.csv`, or all, `G0*_G42.csv`), the names of your
   wave file and of your tide-gauge file, and the start and end of your storm.
3. Run the cells one by one. Section 3 prints the column names it found in the tide-gauge file and
   the highest water level: check them before going on.
4. At the end, `My Drive/coastal_lab/runup_<group>/` contains tables, figures and the forcing for
   QBeach.
```

## When something goes wrong

| Message or problem | What it means | What to do |
|---|---|---|
| `FileNotFoundError: No file matching …` | the file is not in `My Drive/coastal_lab`, or its name is different | check the folder and the name (upper/lower case, extension) |
| `ModuleNotFoundError: No module named …` | the first cell (`%pip install …`) has not been run | run it, then the others again |
| `NameError: name '…' is not defined` | a previous cell has not been run, or the session was restarted | run the cells again from the top |
| the notebook stops and Colab says the runtime disconnected | Colab closes sessions left idle (about 90 minutes) | reconnect and run again from the top: your files in Drive are safe |
| `Read-only file system` / `Permission denied` when saving | you are working in the shared folder or through a shortcut | work in your own `My Drive/coastal_lab` (step 1) |
| the link *Open in Colab* gives an error | the notebook is not reachable on GitHub | use *File → Open notebook → GitHub* or the download, see above |
| the Copernicus login does not work (notebook 01) | wrong credentials, or account not activated | log in once on <https://data.marine.copernicus.eu> and check your e-mail |

Colab is free, but each session has limited memory and time: the notebooks of this lab are
designed to stay well within those limits.
