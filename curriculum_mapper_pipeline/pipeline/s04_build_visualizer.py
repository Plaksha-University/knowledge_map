"""
Stage 4: Interactive Visualizer & Artifact Builder (CKMF Layer 6)
Injects the compiled knowledge graph into the decluttered v2 HTML template
and exports standalone JSON and CSV audit artifacts.
"""
import os, json, csv

def build_visualization_artifacts(data, output_dir, template_path=None):
    os.makedirs(output_dir, exist_ok=True)
    if template_path is None:
        template_path = os.path.join(os.path.dirname(__file__), "template_v2.html")

    with open(template_path, "r", encoding="utf-8") as tf:
        html_template = tf.read()

    app_data_json = json.dumps(data, ensure_ascii=False)
    rendered_html = html_template.replace("__APP_DATA_JSON__", app_data_json)

    html_out = os.path.join(output_dir, "plaksha_curriculum_knowledge_map.html")
    json_out = os.path.join(output_dir, "curriculum_knowledge_graph.json")
    csv_out = os.path.join(output_dir, "curriculum_matrix_audit.csv")

    with open(html_out, "w", encoding="utf-8") as hf:
        hf.write(rendered_html)

    with open(json_out, "w", encoding="utf-8") as jf:
        json.dump(data, jf, indent=2, ensure_ascii=False)

    headers = [
        "Course_ID", "Code", "Title", "Semester", "All_Sem_Folders", "Track",
        "Credits", "Instructor", "Blooms_Level", "Explicit_Prereqs",
        "Implicit_Prereqs", "Ghost_Prereqs", "Tools_Skills", "Audit_Flags"
    ]
    with open(csv_out, "w", newline="", encoding="utf-8") as cf:
        writer = csv.writer(cf)
        writer.writerow(headers)
        for c in data.get("courses", []):
            writer.writerow([
                c.get("id", ""),
                c.get("code", ""),
                c.get("title", ""),
                c.get("sem", ""),
                "; ".join(c.get("all_sems", [])),
                c.get("track", ""),
                c.get("credits", ""),
                c.get("instructor", ""),
                c.get("bloom", ""),
                "; ".join(c.get("explicit_prereqs", [])),
                "; ".join(c.get("implicit_prereqs", [])),
                "; ".join(c.get("ghost_prereqs", [])),
                "; ".join(c.get("tools", [])),
                " | ".join(c.get("audit_flags", []))
            ])

    return {
        "html_path": html_out,
        "json_path": json_out,
        "csv_path": csv_out
    }
