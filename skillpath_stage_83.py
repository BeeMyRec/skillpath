# === Stage 83: Add regression tests for the final demo workflow ===
# Project: SkillPath
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from SkillPathApp import SkillPath


def test_demo_workflow():
    sp = SkillPath("SkillPath")
    goal = sp.create_goal("Python", "Advanced", 30)
    sp.add_milestone(goal, "Completed fundamentals", 10)
    sp.add_milestone(goal, "Built first project", 20)
    sp.log_practice(goal, "Data structures", 45)
    sp.add_resource(goal, "Python Crash Course", "book")
    sp.mark_milestone(goal, "Completed fundamentals")
    assert sp.get_progress(goal) == 30
    assert len(sp.get_resources(goal)) == 1
    assert len(sp.get_milestones(goal)) == 2
    assert sp.get_recent_practice(goal)[-1]["topic"] == "Data structures"
    assert "Python Crash Course" in sp.get_resources(goal)[0]["title"]
    assert sp.get_completed_milestones(goal)[0] == "Completed fundamentals"
