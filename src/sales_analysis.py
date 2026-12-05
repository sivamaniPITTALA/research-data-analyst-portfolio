"""Sales KPI aggregation and category performance analysis."""

from __future__ import annotations

import random
from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Iterable, List


@dataclass(frozen=True)
class SalesRecord:
    order_id: str
    month: str  # YYYY-MM
    region: str
    category: str
    units: int
    unit_price: float

    @property
    def revenue(self) -> float:
        return round(self.units * self.unit_price, 2)


def generate_sales_dataset(n_orders: int = 240, seed: int = 42) -> List[SalesRecord]:
    """Generate a reproducible retail sales dataset across 12 months."""
    rng = random.Random(seed)
    regions = ("South", "West", "North", "East")
    categories = {
        "Electronics": (120.0, 650.0),
        "Office": (15.0, 140.0),
        "Accessories": (10.0, 85.0),
        "Software": (45.0, 299.0),
    }
    cat_names = tuple(categories.keys())
    records: List[SalesRecord] = []

    for i in range(n_orders):
        month = f"2025-{(i % 12) + 1:02d}"
        cat = rng.choice(cat_names)
        low, high = categories[cat]
        records.append(
            SalesRecord(
                order_id=f"ORD-{1000 + i}",
                month=month,
                region=rng.choice(regions),
                category=cat,
                units=rng.randint(1, 8),
                unit_price=round(rng.uniform(low, high), 2),
            )
        )
    return records


def summarize_by_category(records: Iterable[SalesRecord]) -> Dict[str, float]:
    """Compute total revenue per product category sorted descending."""
    totals: Dict[str, float] = defaultdict(float)
    for rec in records:
        totals[rec.category] += rec.revenue
    return {
        k: round(v, 2)
        for k, v in sorted(totals.items(), key=lambda item: item[1], reverse=True)
    }


def summarize_monthly_revenue(records: Iterable[SalesRecord]) -> Dict[str, float]:
    """Compute chronological monthly revenue totals."""
    monthly: Dict[str, float] = defaultdict(float)
    for rec in records:
        monthly[rec.month] += rec.revenue
    return {m: round(monthly[m], 2) for m in sorted(monthly.keys())}


if __name__ == "__main__":
    data = generate_sales_dataset()
    print("Category Revenue:", summarize_by_category(data))
    print("Monthly Revenue:", summarize_monthly_revenue(data))
