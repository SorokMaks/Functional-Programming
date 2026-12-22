def compute_revenue(rows: list[dict]) -> float:
    return sum((item_revenue(record) for record in rows), 0.0)
