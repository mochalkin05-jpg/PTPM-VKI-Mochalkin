from datetime import date, timedelta


def calculate_delivery_cost(weight: float, distance: int, package_type: str,
                            is_express: bool = False) -> tuple[int, str]:
    """Рассчитать цену в рублях и дату прибытия от 3 сентября 2026 г."""
    if (type(weight) not in (int, float) or not 0.1 <= weight <= 50
            or type(distance) is not int or not 1 <= distance <= 5000
            or package_type not in ("обычный", "хрупкий", "опасный")
            or type(is_express) is not bool):
        return -1, "0000-00-00"

    cost = 200 + 5 * distance
    if weight >= 20:
        cost *= 1.5
    elif weight > 5:
        cost *= 1.2
    cost += {"обычный": 0, "хрупкий": 300, "опасный": 1000}[package_type]

    days = (distance + 499) // 500
    if is_express:
        cost *= 2
        days = (days + 1) // 2
    arrival = date(2026, 9, 3) + timedelta(days=days)
    return int(cost), arrival.isoformat()
