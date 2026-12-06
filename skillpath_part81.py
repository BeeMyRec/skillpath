# === Stage 81: Add final README text as a module string with usage examples ===
# Project: SkillPath
USAGE_EXAMPLES = """
# SkillPath usage examples

from skillpath import SkillPath

sp = SkillPath()

# 1. Define a goal
goal = sp.create_goal(
    title="Learn Python",
    description="Master core Python concepts",
    target_date="2025-12-31",
    categories=["Programming", "Self-paced"],
)

# 2. Log a practice session
sp.log_practice(
    goal_id=goal["id"],
    activity="Completed functions module",
    duration_minutes=90,
    notes="Covered decorators and closures",
)

# 3. Add a learning resource
sp.add_resource(
    goal_id=goal["id"],
    name="Python Official Docs",
    url="https://docs.python.org/3",
    category="Documentation",
)

# 4. Track a milestone
sp.record_milestone(
    goal_id=goal["id"],
    title="Finished data structures",
    completed_at="2025-06-15",
)

# 5. View progress
for stat in sp.get_stats(goal_id=goal["id"]):
    print(stat)

sp.save()
"""
