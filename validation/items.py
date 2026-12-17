from math import isfinite

from models.item import ItemData


def validate_weight(data: object) -> float:
    if isinstance(data, bool) or not isinstance(data, (int, float)):
        raise ValueError("Invalid item weight.")

    try:
        weight = float(data)
    except OverflowError as error:
        raise ValueError("Invalid item weight.") from error

    if not isfinite(weight) or weight < 0:
        raise ValueError("Invalid item weight.")

    return weight


def validate_item(data: object) -> ItemData:
    if not isinstance(data, dict):
        raise ValueError("Item must be a dictionary.")

    item_id = data.get("id")
    name = data.get("name")
    category = data.get("category")
    price = data.get("price")
    weight = validate_weight(data.get("weight"))
    description = data.get("description")

    if type(item_id) is not int or item_id <= 0:
        raise ValueError("Invalid item ID.")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Invalid item name.")

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Invalid item category.")

    if type(price) is not int or price < 0:
        raise ValueError("Invalid item price.")

    if not isinstance(description, str) or not description.strip():
        raise ValueError("Invalid item description.")

    return {
        "id": item_id,
        "name": name,
        "category": category,
        "price": price,
        "weight": weight,
        "description": description
    }


def validate_items(data: object) -> list[ItemData]:
    if not isinstance(data, list):
        raise ValueError("Item catalog must be a list.")

    if not data:
        raise ValueError("Item catalog must not be empty.")

    items: list[ItemData] = []
    used_ids: set[int] = set()
    used_names: set[str] = set()

    for entry in data:
        item = validate_item(entry)

        item_id = item["id"]
        normalized_name = item["name"].strip().casefold()

        if item_id in used_ids:
            raise ValueError(f"Duplicate item ID: {item_id}")

        if normalized_name in used_names:
            raise ValueError(
                f"Duplicate item name: {item['name']}"
            )

        used_ids.add(item_id)
        used_names.add(normalized_name)

        items.append(item)

    return items