# Wind Turbine Time Series Analytics — Germany

An offline Python analytics application for exploring and comparing long-term wind conditions
across German cities, extended with a turbine energy-yield layer, an interactive geographic map,
and validation against real turbine measurements. The dashboard uses locally stored hourly
observations from the German Weather Service (DWD) across 26 stations, exposes its
data-preparation method, and provides 12 interactive Plotly views through Dash.

> Portfolio scope: this is a weather-station time-series and wind-energy analytics product for
> turbine-relevant site comparison. It uses a standard power-law hub-height extrapolation and a
> generic reference turbine curve, checked against real NREL turbine data. It is not a turbine
> SCADA, certified energy-yield assessment, or failure-prediction system.

## Highlights

- official hourly wind-speed and wind-direction observations stored locally, from 26 DWD stations
- automatic discovery and city-name resolution of every local station archive
- multi-city comparison with hourly, daily, and monthly aggregation that auto-coarsens on wide
  date ranges
- transparent gap filling: short gaps time-interpolated, longer gaps filled from a month-by-hour
  climatology built from each station's own real readings, with every filled hour flagged
- circular cleaning of wind direction through sine and cosine components
- an interactive choropleth map of the 16 German federal states, highlighting the selected
  cities and animating a zoom to their region
- a turbine energy-yield layer: power-law hub-height extrapolation, a standard 3 MW reference
  power curve, capacity factor, annual energy, and power density per city
- a validation chart plotting the reference power curve directly against real NREL turbine
  measurements
- a Weibull distribution fit over the wind-speed histogram
- a dark "control-room" visual design with a cinematic hero banner
- KPI cards and 12 complementary analytical visualizations

## Dashboard views

1. wind by region — interactive federal-state map
2. turbine power curve with each city's operating point
3. wind-energy potential — capacity-factor ranking by city
4. model validation — real NREL turbine output vs. the reference power curve
5. wind speed over time by city
6. distribution of hourly wind speed, with fitted Weibull curves
7. wind rose — directional frequency by city
8. wind direction vs. wind speed — density heatmap
9. wind-speed variability — mean change per aggregation step
10. average wind-speed heatmap by hour and month
11. monthly wind-speed spread (seasonality by month of year)
12. annual mean wind-speed trend by city

## Quick start

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:8050](http://127.0.0.1:8050) in a browser.

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## How to review the application

1. Keep the default city selection, or switch to Frankfurt and Hamburg (used throughout the
   project documents) for a moderate-wind vs. strong-wind comparison.
2. Read the status line for the measured/filled split before interpreting any chart.
3. Select a city on the map and watch the animated zoom to its federal state.
4. Open the power-curve and capacity-factor charts, then check the NREL validation chart to see
   the model's known simplification reported directly in the app.
5. Switch aggregation from hourly to daily or monthly for a clearer long-term comparison, and use
   the histogram and wind rose to explain why city averages and energy estimates differ.

## Application screenshots

| Overview and KPIs | Geographic context |
| --- | --- |
| ![Dashboard overview](docs/screenshots/01_dashboard_overview.png) | ![Wind region map](docs/screenshots/02_wind_region_map.png) |
| **Turbine power curve** | **Model validation vs. real NREL turbines** |
| ![Turbine power curve](docs/screenshots/03_turbine_power_curve.png) | ![NREL validation](docs/screenshots/05_nrel_model_validation.png) |
| **Long-term comparison** | **Speed distribution with Weibull fit** |
| ![Wind-speed time series](docs/screenshots/06_wind_speed_time_series.png) | ![Histogram with Weibull fit](docs/screenshots/07_wind_speed_histogram_weibull.png) |

All 13 verified captures are indexed in [docs/README.md](docs/README.md).

## Project documents

- [Advanced Project Report — English](output/pdf/Advanced_Project_Report_EN.pdf) / [Deutsch](output/pdf/Advanced_Project_Report_DE.pdf) —
  technical scope, data pipeline, energy modelling, geographic map, NREL validation, and
  limitations, with all 13 application screenshots
- [Recruiter Guide — English](output/pdf/Recruiter_Guide_EN.pdf) / [Deutsch](output/pdf/Recruiter_Guide_DE.pdf) —
  concise review guide, interview prompts, and resume bullets

All four PDFs can be regenerated with:

```bash
pip install -r requirements-docs.txt
python scripts/generate_project_documents.py
```

The document dependency is separate because it is not required to run the dashboard.

## Data preparation and gap filling

The application never alters a real measured value. For each station it builds a complete hourly
time grid between that station's own first and last real reading (never beyond it), then:

- fills gaps of 6 hours or less by time interpolation;
- fills longer gaps from a month-by-hour climatology built from that station's own real readings,
  with circular (sine/cosine) handling for wind direction so 359° and 1° average correctly;
- flags every filled hour in a boolean `Imputed` column.

KPI cards are computed on measured-only rows. The status line reports the exact
measured/filled/total split for the current selection, and the time-series chart marks any
aggregated point that is 50% or more reconstructed with an open marker.

## Wind-energy layer

Measured 10 m wind speed is extrapolated to a 100 m hub height with the standard power-law wind
profile `v(100m) = v(10m) × (100/10)^(1/7)`, then passed through a standard reference power curve
for a 3 MW turbine class (cut-in 3 m/s, rated 12 m/s, cut-out 25 m/s, cubic ramp in between) to
derive a capacity factor, annual energy estimate, and power density per city. This reference curve
is validated directly against real 10-minute, 100 m NREL turbine measurements from four sites —
the technical report documents the resulting gap (the reference curve rates around 12 m/s while
the real turbines rate closer to 15 m/s) rather than hiding it.

## Repository structure

```text
.
├── app.py                              # Multi-city DWD application, energy layer, all callbacks
├── assets/                             # Dark "control-room" stylesheet and hero banner image
├── data/                               # 26 local DWD station archives, Bundesland GeoJSON, NREL CSVs
├── scripts/
│   ├── generate_project_documents.py   # Builds all four PDF deliverables
│   ├── report_content_en.py            # English report and recruiter-guide content
│   └── report_content_de.py            # German report and recruiter-guide content
├── docs/
│   ├── README.md
│   └── screenshots/                    # 13 verified application captures
└── output/pdf/                         # Technical report and recruiter guide, EN + DE
```

## Validation

The documented version was checked by:

- compiling and locally launching `app.py`, with full interactive verification of every control,
  KPI card, and all 12 figures;
- capturing 13 real application states with an automated headless-browser script, so every
  screenshot in the project documents reflects the actual rendered output;
- checking the reference power curve directly against real NREL turbine measurements and
  reporting the resulting gap;
- extracting and rendering all four PDFs for visual review.

## Current limitations

- station measurements are not turbine hub-height measurements; the 100 m figure is a standard
  power-law estimate, not a direct sensor reading
- the reference power curve models a generic 3 MW turbine class, not a site-matched, certified
  curve — see the NREL validation chart for the resulting gap
- the dashboard does not model turbine availability, curtailment, wake effects, or maintenance
  events
- long-gap climatology filling can smooth genuinely missing periods; use the status line and
  reconstructed-point markers to audit this
- the dashboard does not yet export filtered data, saved figures, or a bundled export of the four
  PDF reports
- automated tests, CI, containerization, and production monitoring remain roadmap items

## Author

Ahmed Wezdar
