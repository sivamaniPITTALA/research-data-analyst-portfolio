"""Unit tests for sales KPIs, RFM segmentation, and time-series forecasting."""

from src.customer_segmentation import CustomerRFM, segment_customers
from src.sales_analysis import generate_sales_dataset, summarize_by_category
from src.time_series_forecast import linear_trend_forecast, moving_average


def test_sales_summary_returns_all_categories() -> None:
    records = generate_sales_dataset(n_orders=48, seed=10)
    totals = summarize_by_category(records)
    assert set(totals.keys()) == {"Electronics", "Office", "Accessories", "Software"}
    assert all(val > 0 for val in totals.values())


def test_rfm_segmentation_buckets() -> None:
    customers = [
        CustomerRFM("C1", recency_days=12, frequency=8, monetary=1800.0),
        CustomerRFM("C2", recency_days=40, frequency=4, monetary=600.0),
        CustomerRFM("C3", recency_days=180, frequency=1, monetary=80.0),
    ]
    grouped = segment_customers(customers)
    assert grouped["Champions"] == ["C1"]
    assert grouped["Loyal"] == ["C2"]
    assert grouped["At-Risk"] == ["C3"]


def test_time_series_helpers() -> None:
    series = [100.0, 110.0, 120.0, 130.0]
    assert moving_average(series, window=2) == [105.0, 115.0, 125.0]
    assert linear_trend_forecast(series, horizon=2) == [140.0, 150.0]
