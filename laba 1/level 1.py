def parse_csv(data: str) -> list[dict]:
    return list(csv.DictReader(data.splitlines(keepends=True)))

def item_revenue(record: dict) -> float:
    return float(record.get("quantity", 0)) * float(record.get("price", 0))
