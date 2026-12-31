#!/usr/bin/env python3
"""
Master CLI Orchestrator for the Plaksha Curriculum Knowledge Mapping Pipeline (v2.0)
"""
import argparse
import os
import json
from pipeline.s00_framework_schema import TRACK_SCHEMA, BLOOM_LEXICON, SKILL_TAXONOMY, CPC_CAREER_ROLES
from pipeline.s01_extract_syllabi import scan_syllabus_directory
from pipeline.s02_organize_catalog import load_baseline_catalog, apply_curriculum_mutations
from pipeline.s03_match_and_audit import compute_dag_and_dynamic_audit, compute_flexibility_metrics, compare_curriculum_states
from pipeline.s04_build_visualizer import build_visualization_artifacts

def main():
    parser = argparse.ArgumentParser(description="Plaksha Curriculum Knowledge Map Pipeline v2.0")
    parser.add_argument("--input", default="./extracted_courses", help="Path to raw syllabus folder")
    parser.add_argument("--output", default="./dist", help="Output folder for HTML, JSON, CSV")
    parser.add_argument("--skip-extract", action="store_true", help="Skip raw syllabus scan and use baseline catalog")
    parser.add_argument("--move", action="append", default=[], help="Move course semester, e.g. ME3001:5")
    parser.add_argument("--remove", action="append", default=[], help="Remove course by ID, e.g. CS4101")
    parser.add_argument("--mutations", default=None, help="Path to JSON mutations file")
    parser.add_argument("--diff", action="store_true", help="Print before/after curriculum impact diff")
    args = parser.parse_args()

    print("=== [Stage 0] Loading Epistemic Framework & Ontology Schema ===")
    print(f"  Tracks: {len(TRACK_SCHEMA)} | Bloom Levels: {len(BLOOM_LEXICON)} | Core Skills: {len(SKILL_TAXONOMY)} | CPC Roles: {len(CPC_CAREER_ROLES)}")

    if not args.skip_extract and os.path.exists(args.input):
        print("=== [Stage 1] Scanning Raw Syllabus Directory ===")
        raw_recs = scan_syllabus_directory(args.input)
        print(f"  Scanned {len(raw_recs)} raw syllabus files (.docx/.pdf) across semester folders.")
    else:
        print("=== [Stage 1] Using Reconciled Canonical Baseline Catalog ===")

    print("=== [Stage 2] Organizing Catalog & Applying Mutations ===")
    base_data = load_baseline_catalog()
    moves = list(args.move)
    removals = list(args.remove)
    additions = []
    modifications = []

    if args.mutations and os.path.exists(args.mutations):
        with open(args.mutations, "r", encoding="utf-8") as mf:
            mspec = json.load(mf)
            moves.extend(mspec.get("moves", []))
            removals.extend(mspec.get("removals", []))
            additions.extend(mspec.get("additions", []))
            modifications.extend(mspec.get("modifications", []))

    mut_data = apply_curriculum_mutations(base_data, moves=moves, removals=removals, additions=additions, modifications=modifications)
    print(f"  Active Canonical Courses: {len(mut_data['courses'])} (Mutations applied: {len(mut_data.get('mutation_log', []))})")

    print("=== [Stage 3] Matching Prerequisite DAG, Running Topological Audit & Computing Pathways ===")
    dag_audit = compute_dag_and_dynamic_audit(mut_data)
    print(f"  Explicit Edges: {dag_audit['explicit_edge_count']} | Implicit Edges: {dag_audit['implicit_edge_count']}")
    print(f"  Active Sequencing Clashes: {len(dag_audit['sequencing_clashes'])} | Orphaned Prerequisites: {len(dag_audit['orphaned_prereqs'])}")

    if args.diff:
        diff_rep = compare_curriculum_states(base_data, mut_data)
        print("\n=== [Before vs. After Impact Diff] ===")
        print(json.dumps(diff_rep, indent=2))

    print("\n=== [Stage 4] Building Decluttered v2 Interactive HTML Visualizer & Exports ===")
    out_paths = build_visualization_artifacts(mut_data, args.output)
    for k, v in out_paths.items():
        print(f"  Generated {k}: {v}")

if __name__ == "__main__":
    main()
