"""RFM feature scoring and customer segmentation pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List


@dataclass(frozen=True)
class CustomerRFM:
    customer_id: str
    recency_days: int
    frequency: int
    monetary: float


def assign_rfm_segment(rfm: CustomerRFM) -> str:
    """Classify a customer using deterministic RFM business rules."""
    if rfm.recency_days <= 30 and rfm.frequency >= 6 and rfm.monetary >= 1000.0:
        return "Champions"
    if rfm.recency_days <= 60 and rfm.frequency >= 3:
        return "Loyal"
    if rfm.recency_days > 120:
        return "At-Risk"
    return "Potential"


def segment_customers(customers: Iterable[CustomerRFM]) -> Dict[str, List[str]]:
    """Group customer IDs into behavioral segments."""
    groups: Dict[str, List[str]] = {
        "Champions": [],
        "Loyal": [],
        "Potential": [],
        "At-Risk": [],
    }
    for cust in customers:
        groups[assign_rfm_segment(cust)].append(cust.customer_id)
    return groups


def cluster_with_kmeans(customers: List[CustomerRFM], n_clusters: int = 3) -> List[int]:
    """Fit K-Means clustering on standardized RFM features (requires scikit-learn)."""
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler

    matrix = [[c.recency_days, c.frequency, c.monetary] for c in customers]
    scaled = StandardScaler().fit_transform(matrix)
    model = KMeans(n_clusters=n_clusters, random_state=42, n_init="auto")
    return [int(label) for label in model.fit_predict(scaled)]


if __name__ == "__main__":
    sample = [
        CustomerRFM("C-01", recency_days=10, frequency=9, monetary=2400.0),
        CustomerRFM("C-02", recency_days=45, frequency=4, monetary=720.0),
        CustomerRFM("C-03", recency_days=150, frequency=1, monetary=120.0),
    ]
    print("RFM Segments:", segment_customers(sample))
