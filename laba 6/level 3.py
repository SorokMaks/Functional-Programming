def find_order_by_id(orders: list[dict], order_id: int) -> Optional[dict]:
    found = next((order for order in orders if order.get("id") == order_id), None)
    return OptionalBox(found).map(dict).value 
