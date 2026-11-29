# === Stage 73: Add a lightweight HTML report export ===
# Project: SkillPath
def export_html_report(data, filename="skills_report.html"):
    goals = data.get("goals", [])
    logs = data.get("logs", [])
    resources = data.get("resources", [])
    milestones = data.get("milestones", [])

    total_practice = sum(log.get("minutes", 0) for log in logs)

    html = "<!DOCTYPE html>"
    html += "<html><head><meta charset='utf-8'>"
    html += "<title>SkillPath Report</title>"
    html += "<style>body{font-family:sans-serif;margin:2rem}"
    html += "h1{color:#333}table{border-collapse:collapse;width:100%}"
    html += "td,th{border:1px solid #ddd;padding:8px;text-align:left}"
    html += "section{margin:1.5rem 0}"
    html += "</style></head><body>"
    html += "<h1>SkillPath Report</h1>"
    html += f"<p>Total practice time: {total_practice} minutes</p>"

    html += "<section><h2>Goals</h2><ul>"
    for goal in goals:
        html += f"<li>{goal}</li>"
    html += "</ul></section>"

    html += "<section><h2>Practice Logs</h2><table>"
    html += "<tr><th>Activity</th><th>Minutes</th><th>Date</th></tr>"
    for log in logs:
        html += f"<tr><td>{log.get('activity','')}</td>"
        html += f"<td>{log.get('minutes','')}</td>"
        html += f"<td>{log.get('date','')}</td></tr>"
    html += "</table></section>"

    html += "<section><h2>Resources</h2><ul>"
    for resource in resources:
        html += f"<li>{resource}</li>"
    html += "</ul></section>"

    html += "<section><h2>Milestones</h2><ul>"
    for milestone in milestones:
        html += f"<li>{milestone}</li>"
    html += "</ul></section>"

    html += "</body></html>"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

    return filename
