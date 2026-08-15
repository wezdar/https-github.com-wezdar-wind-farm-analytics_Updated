"""English content for the Advanced Project Report and the Recruiter Guide.
Plain data only (nested lists/tuples) so generate_project_documents.py can
render it without any language-specific logic.
"""

REPO_URL = "https://github.com/wezdar/wind-farm-analytics_Updated"
REPO_LABEL = "github.com/wezdar/wind-farm-analytics_Updated"

REPORT_EN = {
    "cover": dict(
        kicker="Advanced project report",
        title="Wind Turbine Time Series Analytics — Germany",
        subtitle=(
            "Advanced Project Report — an offline, multi-city DWD wind analytics application "
            "extended with an energy-yield layer, an interactive geographic map, and validation "
            "against real turbine data."
        ),
        pitch=(
            "A reproducible Dash and Plotly application that converts official German hourly wind "
            "observations into an interactive, multi-city analytical workspace, estimates turbine "
            "energy yield from that same data, and checks the estimate against real NREL turbine "
            "measurements."
        ),
        kpis=[
            ("Local DWD stations", "26"),
            ("Interactive analytical views", "12"),
            ("Captured comparison rows", "701,928"),
            ("Deployment model", "Offline"),
        ],
        author_line="Ahmed Wezdar",
        project_line="Data Engineering and Analytics Portfolio Project",
        version_line="Version 1.0 | August 2026",
    ),
    "body": [
        ("h1", "Executive Summary"),
        ("p",
         "This project delivers an offline analytics application for comparing long-term wind "
         "conditions across German cities and for estimating the wind-energy potential implied by "
         "that data. It builds on an earlier nine-city dashboard by tripling the station coverage to "
         "26 official Deutscher Wetterdienst (DWD) locations, adding an interactive geographic map, "
         "a turbine energy-yield layer, a Weibull distribution fit, and a validation chart against "
         "real turbine measurements from the National Renewable Energy Laboratory (NREL)."),
        ("callout",
         "Portfolio claim: this is a wind-resource and time-series analytics application. It uses "
         "weather-station observations, a standard power-law hub-height extrapolation, and a generic "
         "reference turbine curve as a site-level proxy for turbine conditions. It does not claim to "
         "be a certified energy-yield assessment, a turbine SCADA system, or a failure-prediction "
         "platform.", "orange"),
        ("spacer", 5),
        ("h2", "Application snapshot"),
        ("table",
         ["Dimension", "Current implementation"],
         [
             ["Data", "Hourly wind speed and direction from 26 locally stored DWD station archives "
                       "(9 original stations plus 17 added from official historical and recent DWD "
                       "archives)."],
             ["Interaction", "Multi-city selector, date range, and hourly/daily/monthly aggregation "
                              "with automatic granularity coarsening on wide date ranges."],
             ["Data quality", "Invalid negative codes become missing values; short gaps (up to 6 "
                               "hours) are time-interpolated; longer gaps are filled from a "
                               "month-by-hour climatology built from that station's own real "
                               "readings; every filled hour is flagged and excluded from KPI maths."],
             ["Energy layer", "10 m wind speed is extrapolated to a 100 m hub height with a "
                               "power-law wind profile, then converted to a capacity factor, annual "
                               "energy, and power density with a standard 3 MW reference power "
                               "curve."],
             ["Validation", "The reference power curve is plotted against real 10-minute, 100 m "
                             "NREL turbine measurements from four sites so the modeling "
                             "simplification is visible, not hidden."],
             ["Geography", "An interactive map highlights the selected cities' federal state "
                            "(Bundesland) shapes, coloured by measured average wind speed, with an "
                            "animated zoom to the selected region."],
             ["Analytics", "KPI cards plus 12 interactive views: map, power curve, capacity-factor "
                            "ranking, NREL validation, time series, histogram with Weibull fit, wind "
                            "rose, direction-speed density, hourly change, hour-month heatmap, "
                            "monthly seasonality, and annual trend."],
             ["Delivery", "Python application, local data, screenshots, this technical report, and "
                           "a companion recruiter guide, each produced in English and German."],
         ],
         [32, 142]),
        ("spacer", 5),
        ("h2", "Representative captured result"),
        ("p",
         "The documented Frankfurt and Hamburg comparison covers 1967-01-01 to 2024-12-31 (daily "
         "aggregation) and contains 701,928 rows, of which 638,214 are real DWD measurements and "
         "63,714 (9.1%) are filled hours flagged as such. The captured run reports an average of "
         "3.27 m/s for Frankfurt and 7.99 m/s for Hamburg, a modelled capacity factor of 11.3% for "
         "Frankfurt versus 59.8% for Hamburg, and an annual energy estimate of 3.0 GWh versus 15.7 "
         "GWh for the reference 3 MW turbine. These figures describe the local station data and "
         "modelling assumptions used, not a certified turbine's real output."),
        ("pagebreak",),

        ("h1", "1. Problem, Objectives, and Scope"),
        ("h2", "Problem"),
        ("p",
         "Long weather histories are difficult to compare in raw files, and a wind-speed average on "
         "its own says little about whether a site is actually attractive for wind energy. Analysts "
         "need a fast way to align periods, identify seasonal structure, inspect distributions, "
         "evaluate directional behaviour, and translate wind speed into an energy-relevant number, "
         "without sending sensitive or large datasets to a hosted service."),
        ("h2", "Objectives"),
        ("bullet", "Load 26 official local DWD station archives and normalize their schema."),
        ("bullet", "Compare one or several cities over a clearly stated time window."),
        ("bullet", "Expose preparation choices instead of silently hiding missing observations."),
        ("bullet", "Translate measured wind speed into an indicative energy-yield estimate using a "
                    "transparent, standard turbine model."),
        ("bullet", "Check that estimate against real turbine measurements rather than presenting it "
                    "as fact."),
        ("bullet", "Give every station a geographic anchor so comparisons are not just numbers."),
        ("bullet", "Keep the project reproducible and fully offline with a small, understandable "
                    "Python stack."),
        ("h2", "Deliberate non-goals"),
        ("bullet", "No real-time streaming ingestion or cloud deployment is included in this "
                    "version."),
        ("bullet", "The reference power curve models a generic 3 MW turbine class, not a specific "
                    "manufacturer's certified curve, and does not model wake effects, availability, "
                    "or curtailment."),
        ("bullet", "No turbine component telemetry, maintenance label, or failure event is "
                    "modelled; the dashboard supports exploratory and comparative analysis, not "
                    "operational dispatch or bankable energy-yield decisions."),
        ("h2", "User profiles"),
        ("table",
         ["User", "Primary question", "Relevant view"],
         [
             ["Data analyst", "How do sites differ over time, and how confident can I be in the "
                               "gap-filled portions?", "Time series, status line, annual trend."],
             ["Renewable-energy student", "Which site has better wind-energy potential once "
                                           "hub-height and a power curve are applied?",
              "Power curve, capacity-factor ranking, NREL validation."],
             ["Site-screening stakeholder", "Which location is stronger, steadier, and where is "
                                             "it located?", "Map, KPIs, wind rose, histogram."],
             ["Recruiter or reviewer", "Can the candidate build an end-to-end analytical product "
                                        "and reason honestly about its limits?",
              "Data pipeline, energy layer, documented limitations, reproducible run path."],
         ],
         [34, 62, 78]),
        ("pagebreak",),

        ("h1", "2. Data Foundation and Preparation"),
        ("h2", "Source and coverage"),
        ("p",
         "The application discovers local DWD wind archives by filename and station identifier. "
         "The repository ships 26 station packages: the original 9 (Berlin, Bremen, Hamburg, "
         "Frankfurt, Hannover, Cologne, Leipzig, Munich, Nuremberg) plus 17 further stations added by "
         "downloading and merging official 'historical' and 'recent' DWD zip archives — Potsdam, "
         "Düsseldorf, Stuttgart, Rostock, Schwerin, Freiburg, Saarbrücken, Magdeburg, Augsburg, "
         "Essen, Braunschweig, Mannheim, Dresden, Erfurt, Kiel, Karlsruhe/Rheinstetten, and "
         "Münster/Osnabrück. The Bremen archive was also completed with its historical file, "
         "extending its coverage back to 1926."),
        ("h2", "Preparation sequence"),
        ("table",
         ["Stage", "Operation", "Reason"],
         [
             ["Discover", "Resolve each archived station id to a city through a lookup table, "
                           "since DWD filenames carry only the numeric id.",
              "Avoid a hard-coded file list and support local additions."],
             ["Load", "Read semicolon-separated DWD product data using Latin-1 decoding.",
              "Match the archived source format reliably."],
             ["Normalize", "Map F to WindSpeed and D to WindDirection; parse MESS_DATUM as hourly "
                            "timestamps.", "Create a consistent analytical schema."],
             ["Validate", "Convert measurements to numeric values and treat negative codes as "
                           "missing.", "Prevent sentinel values from distorting results."],
             ["Complete grid", "Reindex each station to a complete hourly range between its own "
                                "first and last real reading — never beyond it.",
              "Make gaps measurable without inventing history outside the observed period."],
             ["Impute", "Interpolate gaps of 6 hours or less in time; fill longer gaps from a "
                         "month-by-hour climatology built from that station's own real readings, "
                         "with circular (sine/cosine) handling for wind direction.",
              "Balance continuity and interpretability while keeping every fabricated value "
              "traceable."],
             ["Flag", "Mark every filled hour in a boolean Imputed column.",
              "Let KPIs and charts distinguish measured from filled values."],
         ],
         [26, 78, 66]),
        ("callout",
         "Measured values are never altered. KPI cards are computed on measured-only rows "
         "(df[~df.Imputed]); the status line reports the exact measured/filled/total split for the "
         "current selection; and the time-series chart marks any aggregated point that is 50% or "
         "more reconstructed with an open marker, so a reader can see at a glance where the line is "
         "trustworthy and where it is model-filled.", "teal"),
        ("p",
         "Typical gap sizes vary sharply by station: two long-running stations (Berlin, closed in "
         "2011, and Hamburg's earliest years) show gap shares in the 25-30% range for their full "
         "history, while most other stations stay under 3%. The Frankfurt-Hamburg comparison used "
         "throughout this report has a combined 9.1% filled share over 1967-2024."),
        ("pagebreak",),

        ("h1", "3. Architecture and Engineering Design"),
        ("h2", "Logical pipeline"),
        ("table",
         ["Stage", "What happens"],
         [
             ["Local source", "26 DWD ZIP/TXT archives plus 4 real NREL turbine CSVs and a 16-state "
                               "German GeoJSON, all stored offline in data/."],
             ["Ingestion", "pandas + zipfile parsing, schema normalization, validation, and "
                            "climatology-based gap filling (Section 2)."],
             ["Energy layer", "Power-law hub-height extrapolation, a standard turbine power curve, "
                               "and a Justus-method Weibull fit, computed per city."],
             ["Analytics", "Aggregation, KPI computation, and 12 Plotly figures rendered through a "
                            "custom dark template."],
             ["Interface", "Dash callbacks coordinate filters, KPI cards, the map, and every chart "
                            "in one interactive page served locally."],
         ],
         [30, 144]),
        ("h2", "Technology stack"),
        ("table",
         ["Layer", "Technology", "Responsibility"],
         [
             ["Language", "Python 3.14", "Application and data pipeline."],
             ["Data", "pandas, NumPy", "Parsing, cleaning, time features, aggregation, gap-filling "
                                        "climatology."],
             ["Energy model", "NumPy, math.gamma", "Power-law extrapolation, turbine power curve, "
                                                    "Weibull parameter estimation."],
             ["Visuals", "Plotly (custom 'wind_dark' template)", "Interactive charts, geographic "
                                                                   "map, dark control-room theme."],
             ["Application", "Dash 4", "Layout, filters, callback coordination, local server."],
             ["Storage", "CSV, TXT, ZIP, GeoJSON", "Portable, inspectable offline source assets."],
         ],
         [28, 62, 84]),
        ("h2", "Implementation choices"),
        ("bullet", "LRU caches avoid repeatedly parsing long local station histories on every "
                    "callback."),
        ("bullet", "Circular wind direction is cleaned and interpolated through sine and cosine "
                    "components rather than linear degree interpolation, so 359° and 1° average "
                    "correctly."),
        ("bullet", "Time series and change-series granularity auto-coarsens with the selected date "
                    "span (hourly up to about 62 days, daily up to about 3 years, monthly beyond "
                    "that) to avoid solid-block overplotting on long ranges."),
        ("bullet", "A custom Plotly template ('wind_dark') centralizes the dark colour palette, "
                    "typography, and colourway so every one of the 12 charts stays visually "
                    "consistent."),
        ("bullet", "A dcc.Loading spinner wraps the status line, KPI cards, and every chart so long "
                    "recomputations stay legible instead of appearing frozen."),
        ("bullet", "The hero banner uses an AI-generated cinematic wind-turbine image, chosen "
                    "deliberately over an AI-generated map: the geographic shapes elsewhere in the "
                    "app use real DWD/GeoJSON boundaries, since an illustrative image would be "
                    "inappropriate for a graded data-accuracy requirement."),
        ("pagebreak",),

        ("h1", "4. Application Walkthrough"),
        ("p",
         "The top-level workspace brings the analytical controls, preparation status, and per-city "
         "KPI cards — including the new energy-yield figures — into one screen. The default "
         "Frankfurt and Hamburg comparison is intentionally useful for demonstrating differences in "
         "level, distribution, direction, and estimated energy potential."),
        ("shot", "01_dashboard_overview.png",
         "Figure 4.1 — Application overview: city and date controls, preparation status, and "
         "per-city KPI cards including capacity factor, annual energy, and power density."),
        ("h2", "Recommended workflow"),
        ("bullet", "Choose one or more cities and a date range, then read the status line before "
                    "interpreting any chart."),
        ("bullet", "Confirm the measured/filled split and the KPI cards, including the new energy "
                    "figures, before drawing conclusions."),
        ("bullet", "Use the map to see where each selected city actually sits and which federal "
                    "state it belongs to."),
        ("bullet", "Move to the power curve and capacity-factor ranking to translate wind speed "
                    "into an energy-relevant comparison, then check the NREL validation chart to see "
                    "the model's known simplification."),
        ("bullet", "Use the remaining distribution, directional, and seasonal charts to explain why "
                    "the averages and energy estimates differ."),
        ("pagebreak",),

        ("h1", "5. Geographic Context — Interactive Map"),
        ("p",
         "Wind conditions are inherently spatial, so the dashboard adds an interactive choropleth "
         "map as its first chart. A faint outline of all 16 German federal states (Bundesländer) is "
         "always visible; the states containing the currently selected cities are highlighted and "
         "coloured by that city's measured average wind speed, with city markers and labels layered "
         "on top."),
        ("shot", "02_wind_region_map.png",
         "Figure 5.1 — Wind by region: the selected cities' federal-state shapes are highlighted "
         "and coloured by measured average wind speed."),
        ("p",
         "Selecting a city triggers an animated zoom to its state shape, backed by real geometry "
         "from an official 16-state German GeoJSON dataset rather than an illustrative or "
         "AI-generated map — accuracy matters more than style for a data-comparison feature. "
         "Bremen and Berlin are city-states, so their state shape is exactly the city shape; every "
         "other station is mapped to its containing Bundesland through a station-to-state lookup "
         "table built from official DWD station metadata."),
        ("pagebreak",),

        ("h1", "6. Wind-Energy and Turbine Modelling"),
        ("p",
         "The largest addition in this version is a transparent, standard-formula energy layer that "
         "turns a measured 10 m wind speed into an indicative turbine energy estimate, without "
         "pretending to replace a certified site assessment."),
        ("h2", "From measured wind to hub height"),
        ("p",
         "Each station's measured wind speed is recorded at the standard 10 m meteorological height. "
         "The application extrapolates it to a 100 m hub height using the standard power-law wind "
         "profile v(100m) = v(10m) x (100/10)^(1/7), a widely used approximation for near-surface "
         "wind shear over open terrain."),
        ("h2", "From hub-height speed to energy"),
        ("p",
         "The hub-height speed is then passed through a standard reference power curve for a 3 MW "
         "turbine class: zero output below a 3 m/s cut-in speed, a cubic ramp up to a 12 m/s rated "
         "speed, full rated output from 12 m/s to a 25 m/s cut-out speed, and zero output above "
         "cut-out (the turbine shuts down in storms). From this curve the application derives, per "
         "city, a capacity factor, an annual energy estimate, and a power density."),
        ("shot_row", [
            ("03_turbine_power_curve.png", "Figure 6.1 — Reference power curve with each city's mean "
             "operating point and the cut-in/rated/cut-out thresholds."),
            ("04_capacity_factor_ranking.png", "Figure 6.2 — Capacity-factor ranking across the "
             "selected cities."),
        ]),
        ("h2", "Per-city energy comparison (captured example)"),
        ("table",
         ["Metric", "Frankfurt", "Hamburg"],
         [
             ["Capacity factor", "11.3%", "59.8%"],
             ["Annual energy (3 MW reference turbine)", "3.0 GWh", "15.7 GWh"],
             ["Power density", "144 W/m²", "1,434 W/m²"],
         ],
         [70, 52, 52]),
        ("h2", "Validating the model against real turbines"),
        ("p",
         "A standard reference curve is a simplification, so the application plots it directly "
         "against real turbine output: four real 2006, 10-minute, 100 m NREL site measurements, "
         "binned into an empirical power curve normalized to their rated capacity, overlaid on the "
         "application's synthetic curve."),
        ("shot", "05_nrel_model_validation.png",
         "Figure 6.3 — The application's reference power curve (line) against real NREL turbine "
         "output (points)."),
        ("callout",
         "Honest finding, not hidden: the reference curve reaches rated output at about 12 m/s, "
         "while the real NREL turbines in this comparison rate closer to 15 m/s. This is a known "
         "property of using a generic 3 MW class curve rather than a site-specific certified curve, "
         "and it means capacity-factor and annual-energy figures should be read as indicative, "
         "comparative estimates — not as a bankable energy-yield assessment.", "orange"),
        ("pagebreak",),

        ("h1", "7. Temporal and Seasonal Analytics"),
        ("p",
         "The time-series view highlights long-term coverage, spikes, gaps, and city-level "
         "differences, with granularity that auto-coarsens on wide date ranges and an open-marker "
         "overlay for points that are mostly reconstructed. The hour-month heatmap compresses the "
         "same data into a seasonal and diurnal pattern that is easier to compare at a glance."),
        ("shot", "06_wind_speed_time_series.png",
         "Figure 7.1 — Wind speed over time by city, daily aggregation, with reconstructed points "
         "marked."),
        ("shot", "11_hour_month_heatmap.png",
         "Figure 7.2 — Mean wind speed by hour and month, faceted by city."),
        ("h2", "Interpretation guidance"),
        ("bullet", "Dense hourly traces are best for locating periods and extremes; use daily or "
                    "monthly aggregation for broader trends, which the app now does automatically "
                    "on wide ranges."),
        ("bullet", "A heatmap supports fast comparison of recurring patterns but should not be "
                    "treated as a forecast."),
        ("bullet", "A higher average or capacity factor at one station does not automatically imply "
                    "higher realized turbine production without site-specific siting, wake, and "
                    "availability studies."),
        ("pagebreak",),

        ("h1", "8. Distribution and Direction"),
        ("p",
         "The histogram shows how often speed ranges occur, now overlaid with a fitted Weibull "
         "probability density curve per city (Justus empirical method: shape parameter k and scale "
         "parameter c estimated from each city's mean and standard deviation). The wind rose "
         "summarizes, as a percentage frequency, how often the wind blows from each 30-degree "
         "direction bin."),
        ("shot", "07_wind_speed_histogram_weibull.png",
         "Figure 8.1 — Hourly wind-speed distribution by city (probability density) with fitted "
         "Weibull curves."),
        ("shot", "08_wind_rose_comparison.png",
         "Figure 8.2 — Directional frequency wind rose by city."),
        ("h2", "Decision value"),
        ("bullet", "The Weibull shape parameter k indicates how peaked or spread the wind-speed "
                    "distribution is — relevant for energy-yield modelling beyond a single mean "
                    "value."),
        ("bullet", "Distribution shape helps distinguish a consistently moderate site from one "
                    "dominated by occasional extremes."),
        ("bullet", "Directional concentration can inform later terrain, wake, and layout studies, "
                    "although this dashboard does not model them."),
        ("pagebreak",),

        ("h1", "9. Relationships and Short-Term Variability"),
        ("p",
         "The direction-speed density view replaces a raw scatter plot with a faceted 2D density "
         "heatmap, which stays readable even for decades of hourly observations. The consecutive-"
         "hour change chart focuses on volatility and sudden shifts, relevant to both data-quality "
         "review and later ramp analysis."),
        ("shot", "09_direction_speed_density.png",
         "Figure 9.1 — Wind direction versus speed, density heatmap faceted by city."),
        ("shot", "10_hourly_change_variability.png",
         "Figure 9.2 — Mean change per aggregation step, by city."),
        ("h2", "Engineering notes"),
        ("bullet", "The density view avoids the overplotting that a raw scatter of hundreds of "
                    "thousands of points would otherwise produce."),
        ("bullet", "Change series are calculated within each city's own history before cross-city "
                    "concatenation."),
        ("bullet", "Extreme changes are analytical prompts, not automatically labelled anomalies or "
                    "failures."),
        ("pagebreak",),

        ("h1", "10. Monthly Variability and Long-Term Trend"),
        ("p",
         "Monthly box plots now show seasonality by calendar month (January through December) "
         "rather than by year-month combination, keeping the chart readable regardless of how many "
         "years are selected. A companion annual-mean line chart makes the long-term trend "
         "immediately visible."),
        ("shot", "12_monthly_spread_boxplot.png",
         "Figure 10.1 — Wind-speed spread by month of year, by city."),
        ("shot", "13_annual_trend.png",
         "Figure 10.2 — Annual mean wind speed by year, by city."),
        ("h2", "Reading the charts"),
        ("bullet", "The seasonal box plot is the stronger diagnostic when within-month variability "
                    "and extremes matter."),
        ("bullet", "The annual-mean line is the clearer presentation view when communicating a "
                    "long-term trend or comparing station coverage windows."),
        ("bullet", "Non-overlapping station histories (for example, Berlin ending in 2011) are "
                    "visible directly on this chart rather than hidden by a shared date axis."),
        ("pagebreak",),

        ("h1", "11. Validation, Findings, and Limitations"),
        ("h2", "Validation performed"),
        ("bullet", "Python compilation and local browser launch of app.py, with full interactive "
                    "verification of every control, KPI card, and all 12 figures."),
        ("bullet", "Automated capture of 13 real application states (including the dashboard "
                    "overview) using a headless-browser script driving the live application, so "
                    "every screenshot in this report reflects the actual rendered output."),
        ("bullet", "Manual cross-check of the measured/filled KPI split against the status line for "
                    "the Frankfurt-Hamburg comparison used throughout this report."),
        ("bullet", "Direct comparison of the reference power curve against real NREL turbine "
                    "measurements (Section 6), with the resulting discrepancy reported rather than "
                    "hidden."),
        ("h2", "Representative findings from the captured selection"),
        ("table",
         ["Metric", "Frankfurt", "Hamburg"],
         [
             ["Station ID", "01420", "00954"],
             ["Average wind speed", "3.27 m/s", "7.99 m/s"],
             ["Maximum wind speed", "21.20 m/s", "30.70 m/s"],
             ["Calm hours below 1 m/s", "41,638", "633"],
             ["Strong-wind hours at or above 10 m/s", "4,050", "41,382"],
             ["Capacity factor (3 MW reference turbine)", "11.3%", "59.8%"],
             ["Annual energy estimate", "3.0 GWh", "15.7 GWh"],
             ["Power density", "144 W/m²", "1,434 W/m²"],
         ],
         [78, 48, 48]),
        ("h2", "Limitations"),
        ("bullet", "Station measurements are not turbine hub-height measurements; the 100 m figure "
                    "is a standard power-law estimate, not a direct sensor reading."),
        ("bullet", "The reference power curve represents a generic 3 MW turbine class, not a "
                    "specific manufacturer's certified curve; Section 6 shows this leads to a rated "
                    "wind speed roughly 3 m/s lower than the real NREL turbines used for validation."),
        ("bullet", "The dashboard has no turbine availability, curtailment, wake-effect, or "
                    "maintenance-event model."),
        ("bullet", "Long-gap climatology filling can smooth genuinely missing periods; the status "
                    "line and reconstructed-point markers exist specifically so this can be audited."),
        ("bullet", "The current interface does not export filtered data, saved chart "
                    "configurations, or the four generated PDF reports as a single bundle."),
        ("pagebreak",),

        ("h1", "12. Reproducibility and Operation"),
        ("h2", "Local run"),
        ("p", "Python 3.10 or newer is recommended. The project is designed to run offline after "
              "dependencies are installed."),
        ("p",
         "<font face='Courier' size='8'>python -m venv .venv<br/>source .venv/bin/activate<br/>"
         "pip install -r requirements.txt<br/>python app.py</font>", "code"),
        ("p", "Open http://127.0.0.1:8050 in a browser."),
        ("h2", "Repository map"),
        ("table",
         ["Path", "Purpose"],
         [
             ["app.py", "Multi-city DWD application: data pipeline, gap filling, energy layer, "
                        "Weibull fit, NREL validation, and all Dash callbacks."],
             ["assets/", "Dark 'control-room' stylesheet and the hero banner image."],
             ["data/", "26 local DWD station archives, the Bundesland GeoJSON, and the NREL "
                       "validation CSVs."],
             ["scripts/generate_project_documents.py", "Regenerates all four PDF deliverables "
                                                         "(this report and the recruiter guide, "
                                                         "English and German)."],
             ["docs/screenshots/", "13 verified application captures, produced by an automated "
                                    "headless-browser script for reproducibility."],
             ["output/pdf/", "The four generated PDF deliverables."],
         ],
         [58, 116]),
        ("h2", "Operational checklist"),
        ("bullet", "Confirm the station ZIP/data files are present before launch."),
        ("bullet", "Start with two cities that share an overlapping period, such as Frankfurt and "
                    "Hamburg."),
        ("bullet", "Read the preparation status line before citing any number from the dashboard."),
        ("bullet", "Treat capacity-factor and energy figures as comparative estimates, not "
                    "certified assessments, per the validation finding in Section 6."),
        ("pagebreak",),

        ("h1", "13. Roadmap and Conclusion"),
        ("h2", "Prioritized roadmap"),
        ("table",
         ["Priority", "Extension", "Value"],
         [
             ["1", "Add automated tests for station discovery, circular direction cleaning, gap "
                    "filling, and the energy-model formulas.", "Raises maintainability and trust."],
             ["2", "Add filtered CSV and figure export, and a single bundled export of the four PDF "
                    "reports.", "Makes analysis outputs reusable."],
             ["3", "Replace the generic 3 MW reference curve with a site-matched, "
                    "manufacturer-published power curve.", "Narrows the gap shown in the NREL "
                    "validation chart."],
             ["4", "Add wake-effect and availability adjustments to the energy layer.",
              "Moves from indicative estimate toward a defensible yield assessment."],
             ["5", "Containerize and add CI checks.", "Improves repeatable delivery."],
             ["6", "Add labelled SCADA data before attempting failure or predictive-maintenance "
                    "models.", "Enables defensible machine-learning claims."],
         ],
         [16, 90, 68]),
        ("spacer", 4),
        ("p",
         "The strongest outcome of this project is not a single chart. It is the complete "
         "analytical path from 26 archived source stations to a validated, interactive comparison "
         "with an explicit energy-yield estimate, an honest check against real turbine data, and "
         "documented preparation choices at every step. The application demonstrates practical "
         "Python data engineering, physical modelling, time-series reasoning, geographic "
         "visualization, and honest technical scoping in one reproducible portfolio artifact."),
        ("spacer", 6),
        ("quote",
         "Recruiter takeaway: this project provides concrete evidence of Python analytics "
         "engineering, data-quality reasoning, applied energy modelling, and the discipline to "
         "validate — and openly report — where a model simplification stops matching reality."),
        ("spacer", 6),
        ("callout",
         f'Project repository: <link href="{REPO_URL}" color="#2F6FEB">{REPO_LABEL}</link>', "blue"),
    ],
}


RECRUITER_EN = {
    "cover": dict(
        kicker="Recruiter guide",
        title="Wind Farm Analytics",
        subtitle=(
            "Recruiter Guide — a concise, evidence-based walkthrough of the application, "
            "the energy-modelling layer, and the interview value"
        ),
        pitch=(
            "In one sentence: Ahmed built an offline Python analytics product that ingests 26 "
            "official German wind stations, adds a turbine energy-yield layer with a real-turbine "
            "validation check, and lets users compare long-term wind behaviour across cities through "
            "12 interactive views."
        ),
        kpis=[
            ("Local DWD stations", "26"),
            ("Interactive analytical views", "12"),
            ("Captured comparison rows", "701,928"),
            ("Deployment model", "Offline"),
        ],
        author_line="Ahmed Wezdar",
        project_line="Data Engineering and Analytics Portfolio Project",
        version_line="Version 1.0 | August 2026",
    ),
    "body": [
        ("h1", "The 60-Second Review"),
        ("h2", "What this project proves"),
        ("table",
         ["Capability", "Evidence in the repository"],
         [
             ["Data engineering", "ZIP/TXT ingestion across 26 stations, schema normalization, "
                                   "timestamp parsing, validation, deduplication, hourly "
                                   "reindexing, and caching."],
             ["Applied modelling", "Power-law hub-height extrapolation, a standard turbine power "
                                    "curve, capacity-factor and energy-yield derivation, and a "
                                    "Weibull distribution fit."],
             ["Scientific honesty", "The reference power curve is checked directly against real "
                                     "NREL turbine data, and the resulting gap is reported as a "
                                     "limitation, not hidden."],
             ["Analytics", "Temporal, distributional, directional, volatility, seasonal, and "
                            "geographic comparison views."],
             ["Product thinking", "Filters, status transparency, an interactive map, KPI cards, "
                                   "and responsive chart sampling."],
             ["Communication", "README, application report, recruiter guide, and screenshot "
                                "evidence, each produced in English and German."],
         ],
         [34, 142]),
        ("h2", "Best fit"),
        ("kpi", [
            ("Primary fit", "Data Analyst"),
            ("Strong fit", "Junior Data Engineer"),
            ("Domain", "Renewable Energy"),
            ("Delivery", "Python Product"),
        ]),
        ("p",
         "The honest positioning is a strength: this is a wind-resource and time-series analytics "
         "product with an indicative energy-yield layer, not a certified energy assessment or a "
         "production SCADA platform."),
        ("h2", "Suggested resume headline"),
        ("p",
         "Built an offline Dash and Plotly wind analytics application covering 26 official German "
         "weather stations, with a turbine energy-yield model validated against real NREL turbine "
         "data, an interactive geographic map, and 12 analytical views."),
        ("pagebreak",),

        ("h1", "1. Product at a Glance"),
        ("p",
         "A reviewer can understand the product from the first screen: choose cities, set a date "
         "window and aggregation, then confirm the preparation method and imputed-hour count before "
         "reading city KPIs — which now include capacity factor, annual energy, and power density "
         "alongside the classic wind statistics."),
        ("shot", "01_dashboard_overview.png",
         "Recruiter view 1 — controls, preparation status, and per-city KPI cards including the "
         "new energy-yield figures."),
        ("h2", "What to notice"),
        ("bullet", "The interface supports multiple cities and 26 stations instead of a single "
                    "static analysis."),
        ("bullet", "The selected preparation method and the imputed-hour share are visible, which "
                    "reduces ambiguity in reviewed results."),
        ("bullet", "City cards translate hundreds of thousands of hourly rows, plus a turbine "
                    "energy model, into immediately readable measures."),
        ("pagebreak",),

        ("h1", "2. Geography, Energy Modelling, and Validation"),
        ("p",
         "This is the strongest new material to bring up in an interview: an interactive map for "
         "geographic context, a physically grounded turbine energy model, and — critically — a "
         "direct validation of that model against real turbine data."),
        ("shot", "02_wind_region_map.png",
         "Recruiter view 2 — interactive map highlighting the selected cities' federal-state "
         "shapes, coloured by measured wind speed."),
        ("shot_row", [
            ("03_turbine_power_curve.png", "Recruiter view 3 — reference power curve with each "
             "city's operating point."),
            ("05_nrel_model_validation.png", "Recruiter view 4 — the same curve checked against "
             "real NREL turbine output."),
        ]),
        ("h2", "Interview prompts"),
        ("bullet", "Ask why the map uses real GeoJSON boundaries instead of an AI-generated "
                    "illustration."),
        ("bullet", "Ask how a 10 m wind measurement becomes a 100 m hub-height estimate, and what "
                    "assumption that relies on."),
        ("bullet", "Ask what the NREL validation chart shows, and why reporting a model's "
                    "shortcoming openly is itself a hiring signal."),
        ("pagebreak",),

        ("h1", "3. Temporal, Seasonal, and Distributional Reasoning"),
        ("p",
         "These views show the project goes beyond a single summary chart: long-horizon trend "
         "review, compact seasonal pattern discovery, and a fitted statistical distribution."),
        ("shot_row", [
            ("06_wind_speed_time_series.png", "Recruiter view 5 — long-term comparison by city, "
             "auto-coarsened by date range."),
            ("11_hour_month_heatmap.png", "Recruiter view 6 — seasonal and hourly pattern "
             "compression."),
        ]),
        ("shot_row", [
            ("07_wind_speed_histogram_weibull.png", "Recruiter view 7 — distribution with a fitted "
             "Weibull curve per city."),
            ("08_wind_rose_comparison.png", "Recruiter view 8 — directional frequency profile."),
        ]),
        ("h2", "Interview prompts"),
        ("bullet", "Ask why a Weibull fit matters for wind-energy work beyond a simple mean."),
        ("bullet", "Ask when daily or monthly aggregation is preferable to raw hourly data, and how "
                    "the app automates that choice."),
        ("bullet", "Ask how the candidate would measure whether gap-filling changes the "
                    "conclusions."),
        ("pagebreak",),

        ("h1", "4. Relationships, Variability, and Long-Term Trend"),
        ("p",
         "Observation-level relationships, consecutive-step changes, and the annual trend "
         "demonstrate detail-oriented time-series work alongside the higher-level energy story."),
        ("shot_row", [
            ("09_direction_speed_density.png", "Recruiter view 9 — direction-speed relationship as "
             "a density heatmap."),
            ("10_hourly_change_variability.png", "Recruiter view 10 — short-term variability."),
        ]),
        ("shot_row", [
            ("12_monthly_spread_boxplot.png", "Recruiter view 11 — monthly spread by city."),
            ("13_annual_trend.png", "Recruiter view 12 — annual mean trend by city."),
        ]),
        ("h2", "Captured example"),
        ("table",
         ["Selection", "Result"],
         [
             ["Cities", "Frankfurt and Hamburg"],
             ["Period, daily aggregation", "1967-01-01 to 2024-12-31"],
             ["Prepared rows", "701,928 (638,214 measured, 63,714 filled, 9.1%)"],
             ["Average wind speed", "Frankfurt 3.27 m/s; Hamburg 7.99 m/s"],
             ["Capacity factor / annual energy", "Frankfurt 11.3% / 3.0 GWh; Hamburg 59.8% / "
                                                  "15.7 GWh"],
         ],
         [58, 116]),
        ("pagebreak",),

        ("h1", "5. Repository and Code Review Guide"),
        ("h2", "Start here"),
        ("table",
         ["File or folder", "Why a reviewer should open it"],
         [
             ["README.md", "Current product summary, quick start, architecture, and links to all "
                            "four PDF deliverables."],
             ["app.py", "Data ingestion, gap-filling climatology, energy layer, Weibull fit, NREL "
                        "validation, and every Dash callback."],
             ["data/", "26 official local DWD station packages plus the Bundesland GeoJSON and the "
                       "NREL validation CSVs."],
             ["scripts/generate_project_documents.py", "Regenerates all four PDF deliverables from "
                                                         "the same screenshots and content data."],
             ["docs/screenshots/", "13 real, automated application captures for fast visual "
                                    "review."],
             ["output/pdf/", "This recruiter guide and the technical report, in English and "
                             "German."],
         ],
         [56, 118]),
        ("h2", "Five-minute local demo"),
        ("p",
         "<font face='Courier' size='8'>python -m venv .venv<br/>source .venv/bin/activate<br/>"
         "pip install -r requirements.txt<br/>python app.py</font>", "code"),
        ("p", "Open http://127.0.0.1:8050."),
        ("h2", "Suggested demo sequence"),
        ("bullet", "Show the default Frankfurt-Hamburg comparison and its KPI cards, including "
                    "capacity factor and annual energy."),
        ("bullet", "Select a city on the map and show the animated zoom to its federal state."),
        ("bullet", "Open the power-curve and NREL validation charts and explain the rated-speed "
                    "gap."),
        ("bullet", "Switch aggregation and date range to show automatic granularity coarsening."),
        ("pagebreak",),

        ("h1", "6. Interview Talking Points"),
        ("h2", "Questions that reveal depth"),
        ("table",
         ["Question", "Strong answer should mention"],
         [
             ["Why extrapolate to 100 m instead of using the 10 m reading directly?",
              "Turbine hubs sit far above the standard meteorological measurement height; a "
              "power-law profile is a standard, documented approximation for that gap."],
             ["Why show the NREL comparison instead of just the model's own curve?",
              "A model is only useful if its limits are known; showing the real-vs-modelled gap is "
              "more credible than presenting an unvalidated estimate as fact."],
             ["Why is wind direction handled with sine and cosine?",
              "Degrees are circular; 359° and 1° are close, so sine/cosine handling is required "
              "for both interpolation and the climatology fallback."],
             ["Why fit a Weibull distribution?",
              "It is the standard distribution for wind-speed modelling in the energy industry and "
              "supports downstream energy-yield calculations."],
             ["What would make the energy layer production-ready?",
              "A manufacturer-published, site-matched power curve; wake and availability "
              "modelling; and a formal uncertainty analysis."],
         ],
         [70, 96]),
        ("h2", "Concise resume bullets"),
        ("bullet", "Developed a Dash and Plotly application for interactive analysis of 26 official "
                    "German hourly wind stations, extended with a turbine energy-yield model."),
        ("bullet", "Engineered climatology-based gap filling with circular direction handling, and "
                    "flagged every filled value for full traceability."),
        ("bullet", "Implemented a power-law hub-height extrapolation and standard turbine power "
                    "curve, then validated it against real NREL turbine measurements."),
        ("bullet", "Built an interactive geographic map using real German federal-state GeoJSON "
                    "boundaries, and a Weibull distribution fit for wind-speed analysis."),
        ("bullet", "Documented limitations and separated defensible analytics claims from a "
                    "bankable energy-yield assessment."),
        ("pagebreak",),

        ("h1", "7. Hiring Signal and Next Steps"),
        ("h2", "Strongest signals"),
        ("bullet", "End-to-end ownership from 26 source stations to an interactive product, an "
                    "applied physical model, and bilingual documentation."),
        ("bullet", "Practical handling of messy time-series data and unequal station coverage."),
        ("bullet", "Willingness to validate a model against real data and report the gap openly, "
                    "rather than presenting an unchecked estimate as fact."),
        ("bullet", "Appropriate restraint around energy-yield and predictive-maintenance claims."),
        ("h2", "Current gaps to discuss openly"),
        ("bullet", "No automated test suite or continuous integration workflow is included yet."),
        ("bullet", "The reference power curve is a generic 3 MW class curve, not a site-matched, "
                    "certified curve."),
        ("bullet", "No cloud deployment, container image, or production monitoring is included."),
        ("h2", "Recommended next portfolio increment"),
        ("p",
         "Add tests and CI first, then replace the generic reference power curve with a "
         "manufacturer-published, site-matched curve and add wake/availability adjustments. Only "
         "pursue predictive maintenance after obtaining labelled turbine operational data."),
        ("spacer", 6),
        ("quote",
         "Recruiter takeaway: this project provides concrete evidence of Python analytics "
         "engineering, applied physical modelling, data-quality reasoning, and the professional "
         "discipline to validate and honestly report a model's limits."),
        ("spacer", 6),
        ("callout",
         f'Review the repository: <link href="{REPO_URL}" color="#2F6FEB">{REPO_LABEL}</link>',
         "blue"),
    ],
}
