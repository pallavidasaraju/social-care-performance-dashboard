from sample_data import (
    build_dashboard_frame,
    build_indicator_pipeline,
    build_service_dataset,
)


def test_build_service_dataset_has_expected_columns():
    services = build_service_dataset()

    assert {"region", "service_type", "kpi_name", "kpi_value", "target"} <= set(services.columns)
    assert len(services) >= 8


def test_indicator_pipeline_returns_summary_metrics():
    services = build_service_dataset()
    indicators = build_indicator_pipeline(services)

    assert {"indicator", "current_value", "target", "status"} <= set(indicators.columns)
    assert len(indicators) >= 4


def test_dashboard_frame_preserves_region_and_indicator_views():
    services = build_service_dataset()
    frame = build_dashboard_frame(services)

    assert {"region_summary", "indicator_summary"} <= set(frame.keys())
    assert len(frame["region_summary"]) > 0
    assert len(frame["indicator_summary"]) > 0
