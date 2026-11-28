# === Stage 72: Add Markdown report export ===
# Project: SkillPath
def export_report(data, filename="skillpath_report.md"):
    goals = data.get("goals", [])
    logs = data.get("logs", [])
    resources = data.get("resources", [])
    milestones = data.get("milestones", [])

    total_practice_hours = sum(log.get("hours", 0) for log in logs)
    total_practice_minutes = round(total_practice_hours * 60)
    total_log_entries = len(logs)
    total_milestones = len(milestones)
    total_resources = len(resources)

    lines = []
    lines.append("# SkillPath Report")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Goals tracked: {len(goals)}")
    lines.append(f"- Practice log entries: {total_log_entries}")
    lines.append(f"- Total practice time: {total_practice_minutes} minutes ({total_practice_hours:.1f} hours)")
    lines.append(f"- Milestones reached: {total_milestones}")
    lines.append(f"- Resources collected: {total_resources}")
    lines.append("")

    lines.append("## Goals")
    lines.append("")
    for goal in goals:
        lines.append(f"- {goal.get('title', 'Untitled goal')}")
    lines.append("")

    lines.append("## Practice Logs")
    lines.append("")
    for log in logs:
        lines.append(f"- {log.get('skill', 'Unknown skill')}: {log.get('hours', 0)} hours on {log.get('date', 'unknown date')}")
    lines.append("")

    lines.append("## Resources")
    lines.append("")
    for resource in resources:
        lines.append(f"- {resource.get('title', 'Untitled resource')}")
    lines.append("")

    lines.append("## Milestones")
    lines.append("")
    for milestone in milestones:
        lines.append(f"- {milestone.get('title', 'Untitled milestone')}")
    lines.append("")

    report = "\n".join(lines)
    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)
    return report
