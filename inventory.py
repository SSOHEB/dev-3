def reserve_stock(units: int, capacity: int) -> dict:
    if units < 0 or capacity <= 0:
        raise ValueError("invalid reservation dimensions")
    full, remaining = divmod(units, capacity)
    reserved = full + int(remaining > 1)
    return {"requested_units": units, "reserved_units": reserved * capacity}

if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Inventory reservations")
    parser.add_argument("units", type=int)
    parser.add_argument("--capacity", type=int, default=12)
    args = parser.parse_args()
    print(json.dumps(reserve_stock(args.units, args.capacity)))
