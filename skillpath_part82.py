# === Stage 82: Add an end-to-end demo function that prints a complete walkthrough ===
# Project: SkillPath
def demo_end_to_end():
    goal = Goal("Learn Python", "Master core Python", "Beginner", "2026-12-31")
    goal.add_milestone("Basics", "2026-01-15")
    goal.add_milestone("Functions", "2026-02-15")

    log = PracticeLog(goal)
    log.record("Lists & dicts", 45, "Practiced data structures")

    resource = Resource("Python for Everybody", "https://example.com/p4e", "Free", "Video")
    goal.add_resource(resource)

    print("Goal:", goal.title, "| Progress:", goal.progress())
    print("Milestones:", list(goal.milestones.keys()))
    print("Latest log:", log.latest())
    print("Resources:", [r.title for r in goal.resources])
    demo_end_to_end()
