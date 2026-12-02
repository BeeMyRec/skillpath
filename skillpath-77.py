# === Stage 77: Add type hints to older helper functions that are missing them ===
# Project: SkillPath
def load_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path: str, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def parse_date(value: str) -> datetime.date:
    return datetime.datetime.fromisoformat(value).date()


def format_date(value: datetime.date) -> str:
    return value.isoformat()


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def average(values: list) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def find_first(pred: Callable, items: list) -> Any:
    for item in items:
        if pred(item):
            return item
    return None


def merge_dicts(base: dict, override: dict) -> dict:
    result = dict(base)
    result.update(override)
    return result


def group_by(key: Callable, items: list) -> dict:
    grouped: dict = {}
    for item in items:
        grouped.setdefault(key(item), []).append(item)
    return grouped
