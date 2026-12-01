# === Stage 75: Add a validation report that lists warnings and errors ===
# Project: SkillPath
def generate_validation_report(goals, logs, resources, milestones):
    warnings = []
    errors = []

    for goal in goals:
        name = goal.get("name")
        if not name or not name.strip():
            errors.append(f"Goal is missing a name or has an empty name")
        if not isinstance(goal.get("target"), (int, float)) or goal.get("target") < 0:
            warnings.append(f"Goal '{name}' has a missing or invalid target value")

    for log in logs:
        date = log.get("date")
        if not date:
            errors.append(f"Practice log is missing a date")
        hours = log.get("hours")
        if not isinstance(hours, (int, float)) or hours < 0:
            warnings.append(f"Practice log on {date} has a missing or invalid hours value")

    for resource in resources:
        if not resource.get("url"):
            warnings.append(f"Resource '{resource.get('title', 'Untitled')}' is missing a URL")
        elif not resource["url"].startswith(("http://", "https://")):
            warnings.append(f"Resource '{resource.get('title', 'Untitled')}' has a non-URL link")
        if not resource.get("title"):
            warnings.append(f"Resource is missing a title")

    for milestone in milestones:
        if not isinstance(milestone.get("date"), str) or not milestone["date"].strip():
            warnings.append(f"Milestone is missing a valid date")

    report = {
        "warnings": warnings,
        "errors": errors,
        "warning_count": len(warnings),
        "error_count": len(errors),
    }
    return report
