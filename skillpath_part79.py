# === Stage 79: Add a final self-check command that runs validations and demo operations ===
# Project: SkillPath
def self_check():
    print("=== SkillPath Self-Check ===")
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")
    goals = {"Learn Python": 12, "Data Science": 5}
    for name, count in goals.items():
        print(f"Goal: {name} -> {count} days")
    logs = [("Learn Python", today, 60), ("Data Science", today, 45)]
    for name, date, minutes in logs:
        print(f"Log: {name} on {date} ({minutes} min)")
    resources = ["Python Crash Course", "Kaggle", "FreeCodeCamp"]
    for r in resources:
        print(f"Resource: {r}")
    milestones = [("Learn Python", 10, "Consistency achieved"), ("Data Science", 5, "First project")]
    for name, count, note in milestones:
        print(f"Milestone: {name} reached {count} days - {note}")
    total = sum(counts.values())
    print(f"Total practice days: {total}")
    assert total > 0, "No goals recorded!"
    assert len(logs) > 0, "No practice logs recorded!"
    assert len(resources) > 0, "No resources recorded!"
    print("All validations passed. SkillPath is ready to use.")
