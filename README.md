# Research & Data Analyst Portfolio

End-to-end data analytics, statistical exploration, SQL reporting, and predictive modeling portfolio covering retail sales analysis, RFM + K-Means customer segmentation, and time-series demand forecasting.

---

## Portfolio Workflow

```mermaid
flowchart LR
    D["Raw / Synthetic Business Data"] --> EDA["Exploratory Data Analysis & Cleaning"]
    EDA --> SQL["SQL KPI & Cohort Queries"]
    EDA --> SEG["RFM + K-Means Customer Segmentation"]
    EDA --> TS["Time-Series Demand Forecasting"]
```

---

## Projects Included

| Module | File | Focus & Methods |
| :--- | :--- | :--- |
| **Sales & Revenue Analysis** | `src/sales_analysis.py`, `sql/sales_queries.sql` | Monthly revenue trends, category mix, top products, SQL window functions |
| **Customer Segmentation** | `src/customer_segmentation.py` | RFM (Recency, Frequency, Monetary) scoring + K-Means clustering |
| **Time-Series Forecasting** | `src/time_series_forecast.py` | Moving average, trend regression, and seasonal index forecasting |
| **Test Suite** | `tests/test_analytics.py` | Unit tests for KPI aggregation, RFM scoring, and forecast outputs |

---

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Run individual analyses:

```bash
python -m src.sales_analysis
python -m src.customer_segmentation
python -m src.time_series_forecast
```
