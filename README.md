# Social Care Performance Dashboard

This proof-of-concept demonstrates KPI tracking, dashboard views, and simple impact reporting for a care-sector performance framework.

## What it shows

- A synthetic service KPI dataset spanning multiple regions and service types
- Indicator pipeline logic that compares current values with targets
- Dashboard-ready summaries for regional performance and indicator status
- A lightweight visual view of KPI performance by region

## Why it fits Skills For Care

The Skills For Care Performance Analyst role focuses on dashboards, KPIs, performance frameworks, and user-focused reporting. This POC mirrors that work with a compact, stakeholder-friendly performance dashboard.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
pytest tests/ -q
```
