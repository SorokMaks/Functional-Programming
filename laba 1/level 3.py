def top_item(rows: list[dict]) -> Optional[dict]:
    ranked = sorted(rows, key=item_revenue, reverse=True)
    return ranked[0] if ranked else None
