"""Time-series demand trend and moving-average forecasting helpers."""

from __future__ import annotations

from typing import List, Sequence


def moving_average(series: Sequence[float], window: int = 3) -> List[float]:
    """Compute trailing simple moving average over a numeric series."""
    if window < 1:
        raise ValueError("window must be at least 1")
    if len(series) < window:
        raise ValueError("series length must be >= window")
    return [
        round(sum(series[i - window + 1 : i + 1]) / window, 2)
        for i in range(window - 1, len(series))
    ]


def linear_trend_forecast(series: Sequence[float], horizon: int = 3) -> List[float]:
    """Forecast future periods using ordinary least-squares linear trend."""
    n = len(series)
    if n < 2:
        raise ValueError("series must contain at least 2 points")
    if horizon < 1:
        raise ValueError("horizon must be at least 1")

    x_mean = (n - 1) / 2.0
    y_mean = sum(series) / n
    denom = sum((i - x_mean) ** 2 for i in range(n))
    slope = sum((i - x_mean) * (series[i] - y_mean) for i in range(n)) / denom if denom else 0.0
    intercept = y_mean - slope * x_mean

    return [round(intercept + slope * (n + step), 2) for step in range(horizon)]


if __name__ == "__main__":
    monthly_demand = [120, 128, 134, 141, 150, 158, 165]
    print("3-Period Moving Avg:", moving_average(monthly_demand, window=3))
    print("Next 3 Months Forecast:", linear_trend_forecast(monthly_demand, horizon=3))
