import pandas as pd


def build_service_dataset():
    rows = [
        ("North", "Home Care", "Staff Retention", 78, 82),
        ("North", "Residential Care", "Vacancy Rate", 9, 7),
        ("Midlands", "Home Care", "Training Completion", 91, 95),
        ("Midlands", "Residential Care", "Service Quality Score", 86, 88),
        ("South", "Home Care", "Staff Retention", 80, 82),
        ("South", "Residential Care", "Vacancy Rate", 8, 7),
        ("East", "Home Care", "Training Completion", 93, 95),
        ("East", "Residential Care", "Service Quality Score", 89, 88),
    ]
    return pd.DataFrame(rows, columns=["region", "service_type", "kpi_name", "kpi_value", "target"])


def build_indicator_pipeline(services: pd.DataFrame):
    indicators = services.groupby("kpi_name", as_index=False).agg(
        current_value=("kpi_value", "mean"),
        target=("target", "mean"),
    )
    indicators["status"] = indicators.apply(
        lambda row: "on_track" if row["kpi_name"] in {"Vacancy Rate"} and row["current_value"] <= row["target"]
        else ("on_track" if row["current_value"] >= row["target"] else "watch"),
        axis=1,
    )
    indicators = indicators.rename(columns={"kpi_name": "indicator"})
    return indicators


def build_dashboard_frame(services: pd.DataFrame):
    region_summary = services.groupby("region", as_index=False).agg(avg_kpi=("kpi_value", "mean"))
    indicator_summary = build_indicator_pipeline(services)
    return {"region_summary": region_summary, "indicator_summary": indicator_summary}
