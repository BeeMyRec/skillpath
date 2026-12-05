# === Stage 80: Polish user-facing messages, names, and examples for consistency ===
# Project: SkillPath
def celebrate_milestone(self, goal):
    """Congratulate the user when a goal's progress reaches its target."""
    target = goal.target
    if goal.progress >= target:
        print(f"🎉 You reached the milestone for {goal.title}!")
        return
    remaining = target - goal.progress
    print(f"Keep going — {remaining} more {goal.unit} until you hit {goal.title}!")
