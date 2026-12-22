def get_order_totals(orders: list[dict]) -> list[float]:
    return list(map(itemgetter("total"), orders))
