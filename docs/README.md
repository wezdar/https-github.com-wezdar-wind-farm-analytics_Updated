# Project Documentation

## PDF deliverables

- [Advanced Project Report — English](../output/pdf/Advanced_Project_Report_EN.pdf)
- [Advanced Project Report — Deutsch](../output/pdf/Advanced_Project_Report_DE.pdf)
- [Recruiter Guide — English](../output/pdf/Recruiter_Guide_EN.pdf)
- [Recruiter Guide — Deutsch](../output/pdf/Recruiter_Guide_DE.pdf)

## Verified application screenshots

The screenshots were captured from the current `app.py` dashboard with a headless-browser
automation script, with Frankfurt and Hamburg selected, the period 1967-01-01 to 2024-12-31, and
daily aggregation.

1. [Dashboard overview](screenshots/01_dashboard_overview.png)
2. [Wind by region — interactive map](screenshots/02_wind_region_map.png)
3. [Turbine power curve](screenshots/03_turbine_power_curve.png)
4. [Capacity-factor ranking](screenshots/04_capacity_factor_ranking.png)
5. [NREL model validation](screenshots/05_nrel_model_validation.png)
6. [Wind-speed time series](screenshots/06_wind_speed_time_series.png)
7. [Wind-speed histogram with Weibull fit](screenshots/07_wind_speed_histogram_weibull.png)
8. [Wind-rose comparison](screenshots/08_wind_rose_comparison.png)
9. [Direction-speed density heatmap](screenshots/09_direction_speed_density.png)
10. [Hourly change / variability](screenshots/10_hourly_change_variability.png)
11. [Hour-month heatmap](screenshots/11_hour_month_heatmap.png)
12. [Monthly spread box plot](screenshots/12_monthly_spread_boxplot.png)
13. [Annual trend](screenshots/13_annual_trend.png)

## Regeneration

From the repository root:

```bash
pip install -r requirements-docs.txt
python scripts/generate_project_documents.py
```

The script reads the PNG files in `docs/screenshots/` and the content data in
`scripts/report_content_en.py` / `scripts/report_content_de.py`, then writes all four PDFs to
`output/pdf/`.

Screenshots themselves are produced by a separate, one-off Playwright automation (not shipped in
this repository) that drives the live `app.py` server and saves each chart's own rendered element
to `docs/screenshots/`, so every capture reflects the actual application output rather than a
manual crop.
