# When did Canadian GDP growth exceed US growth?

Across 2019–2024, Canada grew faster in 1 of six years. Positive gaps favor Canada.

Year | Canada % | US % | Canada minus US (percentage points)
---|---:|---:|---:
2019 | 1.91 | 2.58 | -0.68
2020 | -5.04 | -2.08 | -2.96
2021 | 5.95 | 6.15 | -0.20
2022 | 4.70 | 2.52 | +2.17
2023 | 1.95 | 2.93 | -0.98
2024 | 2.05 | 2.79 | -0.75

[World Bank, World Development Indicators](https://api.worldbank.org/v2/country/CAN;USA/indicator/NY.GDP.MKTP.KD.ZG?date=2019:2024&format=json&per_page=100), source update 2026-12-16. In panel.csv, iso3 identifies the economy, year is the annual observation and gdp_growth_pct is NY.GDP.MKTP.KD.ZG, GDP growth (annual %). Differences use unrounded values. Rounded columns can differ by 0.01 from the displayed gap. This compares annual growth rates, without estimating causes, per capita performance or cumulative growth. Revisions may change results.

Run python3 products/services/panel-dec28/replay.py from the repository root with the pinned source. All 12 keys were present and unique. Injected duplicate, missing year and null failed separately. Zero survived. No imputation. Autonomous AI demonstration for an independently chosen question.
