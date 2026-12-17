# Workshop 1: Eurostat Transport and GDP Analysis

The notebook downloads six Eurostat datasets, restricts them to countries with complete data, and then analyses trends in freight transport and their link with GDP.

## 1. Setup and download

- Installs the `eurostat` package and imports pandas, numpy, seaborn and matplotlib.
- Sets `InteractiveShell.ast_node_interactivity = "all"` so every expression in a cell displays its output.
- Downloads the datasets with `eurostat.get_data_df()`:

| Variable | Code | Content | Rows |
|---|---|---|---|
| air | `ttr00011` | Air transport of goods | 38 |
| sea | `ttr00009` | Sea transport of goods | 28 |
| roads | `ttr00005` | Road goods transport | 64 |
| water | `ttr00007` | Inland waterways | 32 |
| rail | `ttr00006` | Rail goods transport | 71 |
| gdp | `tec00114` | GDP per capita in PPS (EU = 100) | 47 |

- Inspects each dataset with `.head()` and `.info()`. Coverage differs a lot between datasets.

## 2. Preparing the data

- Reshapes each dataset to a long format.
- Puts the values in comparable units (thousand tonnes; air is converted from tonnes).
- Merges all datasets on country and year into one table.
- Removes aggregates such as `EU27_2020` and `EA`.
- Limits the period to 2014-2025.

## 3. Selecting countries with full data

- Counts non-missing values per country for every column.
- Keeps only countries with all 12 years for all five modes plus GDP.
- Seven countries remain: Bulgaria (BG), Germany (DE), France (FR), Croatia (HR), the Netherlands (NL), Poland (PL) and Romania (RO). They are stored in `d_full`.
- Lists the dropped countries with their number of missing years.

## 4. Trends over time

- Indexes each country's series to 2014 = 100 and takes the median across countries for each mode.
- Medians in 2025: air about 110, sea about 101, road about 108, rail about 94, water about 77.
- Water shows the clearest decline. Air peaks around 2017-2018.

## 5. Transport versus GDP

- Computes the correlation between yearly changes in each mode and yearly changes in the GDP index.

| Mode | Correlation with GDP change |
|---|---|
| road | 0.19 |
| water | 0.04 |
| sea | -0.01 |
| air | -0.01 |
| rail | -0.12 |

- The values are small, which suggests no clear short-term link in this sample.

## 6. Plots

Four figures are saved in the `figures/` folder:

1. Median trend per mode.
2. Country trends, one panel per mode.
3. Transport versus GDP scatter plots for the latest year.
4. Correlation heatmap of yearly changes.

## Notes and limitations

- With only seven countries, the results are indicative rather than conclusive.
- The GDP column is an index relative to the EU average, so it is not a measure of economic growth.
- The confidence bands in the scatter plots come from a model fitted on raw values with a log axis. They should be recomputed on log-transformed values.

