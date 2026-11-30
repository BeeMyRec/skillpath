# === Stage 74: Add a snapshot comparison helper for before/after states ===
# Project: SkillPath
def snapshot_comparison(before, after):
    before = dict(before)
    after = dict(after)
    keys = sorted(set(before) | set(after))
    added = {}
    removed = {}
    changed = {}
    for key in keys:
        b = before.get(key)
        a = after.get(key)
        if b is None and a is not None:
            added[key] = a
        elif b is not None and a is None:
            removed[key] = b
        elif b != a:
            changed[key] = {"before": b, "after": a}
    return {"added": added, "removed": removed, "changed": changed}
