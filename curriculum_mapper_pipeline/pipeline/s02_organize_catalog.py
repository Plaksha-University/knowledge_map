"""
Stage 2: Canonical Catalog Organization, Deduplication & Mutation Engine (CKMF Layer 2)
Loads the canonical 101-course catalog (reconciled from 116 raw syllabus files)
and applies structural mutations:
  - Moving a course across semesters (--move COURSE_ID:NEW_SEM)
  - Removing/retiring a course (--remove COURSE_ID)
  - Modifying course attributes or prerequisites (--modify JSON_SPEC)
  - Introducing a new course (--add JSON_SPEC)
"""
import os, json, copy

def load_baseline_catalog(baseline_json_path=None):
    if baseline_json_path is None:
        baseline_json_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "baseline_graph.json")
    with open(baseline_json_path, "r", encoding="utf-8") as f:
        return json.load(f)

def apply_curriculum_mutations(catalog_data, moves=None, removals=None, additions=None, modifications=None):
    """
    Applies a batch of curriculum edits to a deep copy of catalog_data and records a mutation log.
    """
    data = copy.deepcopy(catalog_data)
    mutation_log = []
    courses = data.get("courses", [])
    course_map = {c["id"]: c for c in courses}

    # 1. Removals
    if removals:
        for cid in removals:
            cid = cid.strip()
            if cid in course_map:
                removed_c = course_map.pop(cid)
                courses = [c for c in courses if c["id"] != cid]
                mutation_log.append({
                    "type": "REMOVE",
                    "course_id": cid,
                    "summary": f"Removed {removed_c['code']} ({removed_c['title']}) from Semester {removed_c['sem']}"
                })
        data["courses"] = courses

    # 2. Semester Moves (e.g. "ME3001:5")
    if moves:
        for mv in moves:
            if ":" not in mv:
                continue
            cid, new_sem_str = mv.split(":", 1)
            cid = cid.strip()
            new_sem = int(new_sem_str.strip())
            if cid in course_map:
                c = course_map[cid]
                old_sem = c["sem"]
                c["sem"] = new_sem
                c["_mutated"] = f"Moved S{old_sem}->S{new_sem}"
                mutation_log.append({
                    "type": "MOVE",
                    "course_id": cid,
                    "old_sem": old_sem,
                    "new_sem": new_sem,
                    "summary": f"Moved {c['code']} ({c['title']}) from Sem {old_sem} -> Sem {new_sem}"
                })

    # 3. Modifications
    if modifications:
        for mod in modifications:
            cid = mod.get("id")
            if cid in course_map:
                c = course_map[cid]
                for k, v in mod.items():
                    if k != "id":
                        c[k] = v
                c["_mutated"] = "Modified"
                mutation_log.append({
                    "type": "MODIFY",
                    "course_id": cid,
                    "summary": f"Modified {c['code']} ({c['title']})"
                })

    # 4. Additions
    if additions:
        for new_c in additions:
            cid = new_c["id"]
            new_c["_mutated"] = f"Added in S{new_c.get('sem', 4)}"
            courses.append(new_c)
            course_map[cid] = new_c
            for uid in new_c.get("unlocks", []):
                if uid in course_map and cid not in course_map[uid].get("explicit_prereqs", []):
                    course_map[uid].setdefault("explicit_prereqs", []).append(cid)
            mutation_log.append({
                "type": "ADD",
                "course_id": cid,
                "summary": f"Introduced {new_c.get('code', cid)} ({new_c.get('title', '')}) in Sem {new_c.get('sem', 4)}"
            })
        data["courses"] = courses

    data["mutation_log"] = mutation_log
    return data
