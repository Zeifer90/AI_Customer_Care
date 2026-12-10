import json
from pathlib import Path

def get_order_by_id(order_id):

    file_path = Path(__file__).parent / "orders.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    for order in data["orders"]:
        if order["order_id"] == order_id:
            return order

    return None
