# === Stage 78: Refactor one large function into smaller helpers while preserving behavior ===
# Project: SkillPath
def parse_log_line(line):
    parts = line.split("|")
    if len(parts) != 5:
        raise ValueError(f"Expected 5 fields, got {len(parts)}: {line!r}")
    date, activity, duration, note, level = parts
    return SkillLog(date, activity, duration, note, level)


def validate_log(log):
    if not log.date:
        raise ValueError("Date is required")
    if not log.activity:
        raise ValueError("Activity is required")
    if not log.duration:
        raise ValueError("Duration is required")
    try:
        hours = float(log.duration)
    except ValueError:
        raise ValueError(f"Invalid duration: {log.duration!r}")
    if hours < 0:
        raise ValueError("Duration cannot be negative")
    if log.level not in LEVELS:
        raise ValueError(f"Invalid level: {log.level!r}")
    return log


def format_log_summary(log):
    return (
        f"{log.date} | {log.activity} | {log.duration}h | "
        f"{log.level} | {log.note}"
    )


def compute_weekly_totals(logs, start_date, end_date):
    totals = defaultdict(float)
    for log in logs:
        if start_date <= log.date <= end_date:
            totals[log.activity] += float(log.duration)
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


def compute_streak(logs):
    dates = sorted({log.date for log in logs})
    if not dates:
        return 0
    streak = 1
    for previous, current in zip(dates, dates[1:]):
        delta = (current - previous).days
        if delta == 1:
            streak += 1
        elif delta > 1:
            break
    return streak
