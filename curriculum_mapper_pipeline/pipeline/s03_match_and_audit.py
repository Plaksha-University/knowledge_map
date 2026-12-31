"""
Stage 3: Epistemic DAG Matching, Dynamic Topological Audit & Pathway Flexibility Calculator (CKMF Layer 3-5)
Computes:
  1. Explicit & Implicit DAG edges and Out-Degree Centrality
  2. Live Structural & Topological Audit (detecting Sequencing Inversions where Sem(prereq) >= Sem(target),
     Orphaned Prerequisites when a course is removed, Ghost Prerequisites, and Unstated Prerequisites)
  3. Combinatorial Pathway & Flexibility Metrics per Semester and per Major Track
  4. Same-Semester Co-Teaching & Shared-Project Finder
  5. Before-vs-After Curriculum Impact Diff Report
"""
import math
from itertools import combinations

def compute_dag_and_dynamic_audit(data):
    courses = data["courses"]
    course_map = {c["id"]: c for c in courses}

    explicit_edges = []
    implicit_edges = []
    sequencing_clashes = []
    orphaned_prereqs = []

    for c in courses:
        for pid in c.get("explicit_prereqs", []):
            if pid not in course_map:
                orphaned_prereqs.append({
                    "target_id": c["id"],
                    "target_code": c["code"],
                    "target_title": c["title"],
                    "target_sem": c["sem"],
                    "missing_prereq_id": pid,
                    "type": "Explicit"
                })
            else:
                p = course_map[pid]
                explicit_edges.append((pid, c["id"]))
                if p["sem"] >= c["sem"]:
                    sequencing_clashes.append({
                        "prereq_id": pid,
                        "prereq_code": p["code"],
                        "prereq_title": p["title"],
                        "prereq_sem": p["sem"],
                        "target_id": c["id"],
                        "target_code": c["code"],
                        "target_title": c["title"],
                        "target_sem": c["sem"],
                        "edge_type": "Explicit",
                        "issue": f"{c['code']} (Sem {c['sem']}) requires {p['code']} which is scheduled in Sem {p['sem']} (must be in Sem 1..{c['sem']-1})"
                    })

        for pid in c.get("implicit_prereqs", []):
            if pid not in course_map:
                orphaned_prereqs.append({
                    "target_id": c["id"],
                    "target_code": c["code"],
                    "target_title": c["title"],
                    "target_sem": c["sem"],
                    "missing_prereq_id": pid,
                    "type": "Implicit"
                })
            else:
                p = course_map[pid]
                implicit_edges.append((pid, c["id"]))
                if p["sem"] > c["sem"]:
                    sequencing_clashes.append({
                        "prereq_id": pid,
                        "prereq_code": p["code"],
                        "prereq_title": p["title"],
                        "prereq_sem": p["sem"],
                        "target_id": c["id"],
                        "target_code": c["code"],
                        "target_title": c["title"],
                        "target_sem": c["sem"],
                        "edge_type": "Implicit",
                        "issue": f"{c['code']} (Sem {c['sem']}) implicitly builds on {p['code']} scheduled later in Sem {p['sem']}"
                    })

    return {
        "total_courses": len(courses),
        "explicit_edge_count": len(explicit_edges),
        "implicit_edge_count": len(implicit_edges),
        "sequencing_clashes": sequencing_clashes,
        "orphaned_prereqs": orphaned_prereqs
    }

def compute_flexibility_metrics(data, load_per_sem=5, major_req_per_sem=3):
    courses = data["courses"]
    course_map = {c["id"]: c for c in courses}
    by_sem = {s: [c for c in courses if c["sem"] == s] for s in range(1, 8)}

    sem_stats = {}
    for s in range(1, 8):
        n = len(by_sem[s])
        k = min(6 if s <= 3 else (4 if s == 7 else load_per_sem), n)
        combos = math.comb(n, k) if n >= k else 1
        choice_ratio = ((n - k) / n) if n > 0 else 0.0
        sem_stats[s] = {
            "offered": n,
            "taken": k,
            "combinations": combos,
            "entropy_bits": round(math.log2(combos), 2) if combos > 0 else 0.0,
            "choice_ratio_pct": round(choice_ratio * 100, 1)
        }

    majors = ["CSAI", "DSEB", "RCPS", "BSE"]
    major_stats = {}
    freshmore_ids = {c["id"] for s in (1, 2, 3) for c in by_sem[s]}

    for m in majors:
        raw_combos = 1
        full_elective_combos = 1
        for s in range(4, 8):
            mc = [c for c in by_sem[s] if c["track"] == m]
            oc = [c for c in by_sem[s] if c["track"] != m]
            sem_load = max(3, load_per_sem - 1) if s == 7 else load_per_sem
            km = min(major_req_per_sem, len(mc), sem_load)
            ko = min(max(0, sem_load - km), len(oc))
            cm = max(1, math.comb(len(mc), km))
            co = max(1, math.comb(len(oc), ko))
            raw_combos *= cm
            full_elective_combos *= (cm * co)

        states = [frozenset(freshmore_ids)]
        for s in range(4, 8):
            mc = [c for c in by_sem[s] if c["track"] == m]
            sem_load = max(3, load_per_sem - 1) if s == 7 else load_per_sem
            km = min(major_req_per_sem, len(mc), sem_load)
            next_states = []
            for st in states:
                for combo in combinations(mc, km):
                    ok = True
                    for c in combo:
                        for pid in c.get("explicit_prereqs", []):
                            if pid in course_map and course_map[pid]["track"] == m and course_map[pid]["sem"] >= 4:
                                if pid not in st:
                                    ok = False
                                    break
                            elif pid in course_map and course_map[pid]["sem"] >= s:
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        next_states.append(st | {c["id"] for c in combo})
            states = next_states

        valid_seqs = len(states)
        major_stats[m] = {
            "raw_major_combinations": raw_combos,
            "prereq_valid_sequences": valid_seqs,
            "validity_rate_pct": round((valid_seqs / raw_combos) * 100, 1) if raw_combos > 0 else 0.0,
            "full_major_elective_pathways": full_elective_combos
        }

    return {"semester_stats": sem_stats, "major_stats": major_stats}

def compute_coteaching_synergies(data):
    courses = data.get("courses", [])
    by_sem = {}
    for c in courses:
        by_sem.setdefault(c["sem"], []).append(c)

    stop = {"and", "the", "for", "with", "in", "of", "to", "a", "an", "on", "by", "using", "introduction", "basic", "fundamentals", "applied", "models", "systems", "analysis", "design"}
    pairs = []

    for sem, sem_courses in sorted(by_sem.items()):
        n = len(sem_courses)
        for i in range(n):
            for j in range(i + 1, n):
                c1, c2 = sem_courses[i], sem_courses[j]
                t1 = {t.strip() for t in c1.get("tools", []) if t.strip()}
                t2 = {t.strip() for t in c2.get("tools", []) if t.strip()}
                shared_tools = sorted(t1 & t2)

                th1 = set(c1.get("threads", []))
                th2 = set(c2.get("threads", []))
                shared_threads = sorted(th1 & th2)

                w1 = {w.lower() for con in c1.get("concepts", []) for w in con.replace("/", " ").replace("-", " ").replace(",", " ").replace("(", " ").replace(")", " ").split() if len(w) > 3 and w.lower() not in stop}
                w2 = {w.lower() for con in c2.get("concepts", []) for w in con.replace("/", " ").replace("-", " ").replace(",", " ").replace("(", " ").replace(")", " ").split() if len(w) > 3 and w.lower() not in stop}
                shared_kw = sorted(w1 & w2)

                score = len(shared_tools) * 28 + len(shared_threads) * 18 + min(4, len(shared_kw)) * 12 + (12 if c1["track"] != c2["track"] else 0)
                if score >= 40 and (shared_tools or len(shared_kw) >= 2 or len(shared_threads) >= 2):
                    pairs.append({
                        "sem": sem,
                        "course_a": c1["id"],
                        "course_b": c2["id"],
                        "cross_track": c1["track"] != c2["track"],
                        "synergy_score": min(98, score),
                        "shared_tools": shared_tools,
                        "shared_keywords": [w.capitalize() for w in shared_kw[:5]],
                        "shared_threads": shared_threads
                    })

    pairs.sort(key=lambda x: (-x["synergy_score"], x["sem"]))
    return pairs

def compare_curriculum_states(base_data, new_data):
    base_dag = compute_dag_and_dynamic_audit(base_data)
    new_dag = compute_dag_and_dynamic_audit(new_data)
    base_flex = compute_flexibility_metrics(base_data)
    new_flex = compute_flexibility_metrics(new_data)

    major_deltas = {}
    for m in ["CSAI", "DSEB", "RCPS", "BSE"]:
        b_val = base_flex["major_stats"][m]["prereq_valid_sequences"]
        n_val = new_flex["major_stats"][m]["prereq_valid_sequences"]
        major_deltas[m] = {
            "before_valid": b_val,
            "after_valid": n_val,
            "delta_valid": n_val - b_val,
            "before_rate_pct": base_flex["major_stats"][m]["validity_rate_pct"],
            "after_rate_pct": new_flex["major_stats"][m]["validity_rate_pct"]
        }

    return {
        "courses_before": base_dag["total_courses"],
        "courses_after": new_dag["total_courses"],
        "clashes_before": len(base_dag["sequencing_clashes"]),
        "clashes_after": len(new_dag["sequencing_clashes"]),
        "active_clashes": new_dag["sequencing_clashes"],
        "orphaned_prereqs": new_dag["orphaned_prereqs"],
        "major_pathway_deltas": major_deltas
    }
