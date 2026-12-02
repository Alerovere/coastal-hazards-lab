# Water levels: Venice tide gauges

```{admonition} At a glance
:class: note
**Step 5** · Level 1 · Comune di Venezia website

**You need:** the year of your event

**You get:** the tide-gauge CSV of that year, in your `coastal_lab` folder: notebook 02 converts it
```

The water level used in XBeach and in the runup calculation is the **still water level**
(SWL): astronomical tide + storm surge (+ the slow rise of mean sea level). Venice has one of
the longest tide-gauge records in the world, available from three sources.

## Which station?

| Station | Where | Record (free download) | Best for |
|---|---|---|---|
| **Piattaforma Acqua Alta (ISMAR-CNR)** | offshore, ~15 km from the coast, 16 m depth | 1983–present | **open-coast** water level: recommended for Cavallino |
| **Punta della Salute** | historical centre of Venice, inside the lagoon | hourly 1983–2023 (Comune di Venezia); from 1924 (ISPRA) | events before 1983; comparison |

```{important}
Since October 2020 the **MOSE** barriers are raised during *acqua alta*. Water levels inside
the lagoon (Punta della Salute) during those events no longer represent the sea. For events
after 2020 always use the **offshore platform**. For older events, compare the two stations:
lagoon levels lag behind and can differ from the open sea.
```

## Download

**Comune di Venezia – Centro Previsioni e Segnalazioni Maree** (no registration):

- Acqua Alta platform: <https://www.comune.venezia.it/it/content/3-piattaforma-ismar-cnr>
  → *Piattaforma ISMAR-CNR: dati di archivio* (a single ZIP with all years);
- Punta della Salute: <https://www.comune.venezia.it/it/content/2-punta-salute-canale-giudecca>
  → yearly CSV files of hourly values.

**ISPRA – Servizio Laguna di Venezia** (free registration for yearly downloads, records back
to 1924 for Punta della Salute): <https://www.venezia.isprambiente.it/rete-meteo-mareografica>.

## Format and conversions

The archive files are CSV with `;` as separator and dates as `dd/mm/yyyy hh:mm`. Three
conversions are needed before using the data:

| Issue | Value in the files | Convert to |
|---|---|---|
| Units | metres (check the header: some products use cm) | metres |
| Time | **solar time UTC+1 all year** (no daylight saving) | **UTC**, like the wave data: subtract 1 hour |
| Vertical datum | **ZMPS** (Zero Mareografico di Punta della Salute 1897) | **Genova 1942**: $H_{G42} = H_{ZMPS} - 0.2356$ m |

**With notebook 02 you do not have to convert anything by hand**: put the downloaded CSV file of
your event year in your Drive folder `coastal_lab`, write its name (or a pattern such as
`Piattaforma*.csv`) in the notebook settings, and the notebook applies the three conversions.
Check the values it prints.

Without the notebook, the script `scripts/python/water_levels.py` reads a Comune di Venezia file, applies the three
conversions, cuts the event window and merges it with your wave CSV:

```bash
python scripts/python/water_levels.py --input Piattaforma_2019.csv \
       --start 2019-11-10 --end 2019-11-15 --waves waves_event.csv --out forcing_event.csv
```

Open the input file first and check the name of the date and level columns; pass them with
`--time-col` and `--level-col` if the script does not recognise them.

## Questions for your report

- What was the maximum water level of your event above ZMPS (the number reported in the news)
  and in Genova 1942?
- How much of it was astronomical tide and how much surge? The Comune di Venezia publishes the
  astronomical tide forecasts for each year.
