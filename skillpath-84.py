# === Stage 84: Add final cleanup for unused helpers and duplicate code ===
# Project: SkillPath
def _safe_divide(numerator, denominator):
    if denominator == 0:
        return 0.0
    return numerator / denominator


def _get_item_by_id(items, item_id):
    for item in items:
        if item.get("id") == item_id:
            return item
    return None


def _remove_empty_fields(data):
    return {key: value for key, value in data.items() if value is not None}


def _format_progress(current, target):
    return _safe_divide(current, target) * 100


def _clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


def _sort_by_date(items):
    return sorted(items, key=lambda item: item.get("date", ""), reverse=True)


def _deduplicate_by_key(items, key):
    seen = set()
    result = []
    for item in items:
        identifier = item.get(key)
        if identifier not in seen:
            seen.add(identifier)
            result.append(item)
    return result
