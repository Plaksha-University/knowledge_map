# Architecture & Design Decisions — Plaksha Curriculum Knowledge Map

This document records **why** key technical, data, UX, and hosting choices were made for the Plaksha University Curriculum Knowledge Map. For *what* each pipeline stage and tab does, see `DOCUMENTATION_v2_0.md` and `README.md`.

---

## ADR-01: Reproducible 5-Stage Python Pipeline & Single-File HTML App
- **Decision:** Compile all curriculum data through a deterministic Python pipeline (`run_pipeline.py`, stages `s00`–`s04`) into a single self-contained HTML visualizer plus JSON/CSV exports (`dist/`).
- **Why:** Faculty and reviewers can open or host the interactive map with zero backend server, database, or build-step lock-in. Re-running `python curriculum_mapper_pipeline/run_pipeline.py --skip-extract` deterministically rebuilds the app from `data/baseline_graph.json`.
- **Source Data Boundary:** The **116 raw `.docx`/`.pdf` syllabus files** are intentionally **not** committed to Git (file size and internal faculty document governance). Keep raw syllabi in the shared Drive folder and link that folder in `README.md` if Stage 1 extraction (`s01_extract_syllabi.py`) ever needs to be re-run from scratch.

## ADR-02: Canonical Catalog Reconciliation (116 Raw → 101 Courses)
- **Decision:** Reconcile duplicate/variant syllabus files into **101 canonical courses** across Semesters 1–7 (`Sem 1`: 6, `Sem 2`: 9, `Sem 3`: 6, `Sem 4`: 23, `Sem 5`: 25, `Sem 6`: 21, `Sem 7`: 11).
- **Key Track & Semester Placements:**
  - `EC3004` placed in **Sem 5** (`DSEB`)
  - `ET3005` placed in **Sem 4** (`DSEB`)
  - `BU3002` categorized under **`ETHUM`**
- **Prerequisite Graph:** **240 total edges** (**73 explicit**, **167 implicit**). All **3 active sequencing clashes** are preserved in the baseline so the Audit and Editor views demonstrate real issues:
  - `CS2022` (Sem 4) requires `CS2001` (Sem 4)
  - `EC3004` (Sem 5) requires `EC2002` (Sem 5)
  - `RO4102` (Sem 7) requires `ME3001` (Sem 7)
- **Why:** Keeping verified clashes visible (with **0** orphaned prerequisites) lets stakeholders inspect and simulate fixes (`CS2001:2`, `EC2002:4`, `ME3001:5`) rather than hiding data inconsistencies.

## ADR-03: Integrating Useful Legacy Features Without Rewriting Matching Logic
- **Decision:** Bring forward **CPC Career Role Matching** (8 roles, bottom-up & top-down) and the **Same-Semester Co-Teaching & Shared-Project Finder** from the previous version of the knowledge map, powered by the existing v2 course schema (`concepts`, `tools`, `skills_matrix`, `bloom`).
- **Why:** Delivers the high-value faculty and student use cases without introducing a separate, harder-to-maintain 4-parameter matching model that would fork the prerequisite graph logic.

## ADR-04: Feature-Flagged User-Testing Cuts (`UI_VISIBILITY_CONFIG`)
- **Decision:** Implement the Nov 18, 2026 pre-user-testing review trims on branch `v2.1-usertesting` behind a runtime **`UI_VISIBILITY_CONFIG`** toggle (`USER_TESTING` default vs. `FULL_MAINTAINER` via `?mode=full` or the footer toggle) instead of deleting components.
- **Why:** Keeps user testing focused and scannable while preserving every maintainer panel for debugging, faculty audits, and instant rollback if testers actually ask for a hidden control.
- **Summary of Key v2.1 Cuts & Reframings:**
  - **Header:** Hides `Courses` and `DAG Links` counters; keeps clickable **Prerequisite Clashes** counter (→ Tab 3), `Modified Scenario` badge/banner, and compact `⬇ Export ▾` dropdown.
  - **Tab 1 (Map):** Hides maintainer controls row (`Show 116 Raw Files`, `Detailed Cards`, quick semester-move in drawer); defaults **Show Inferred Links** to **OFF**; collapses secondary drawer sections (Tools, Audit Notes, Studio Bridges) while keeping clash alerts visible.
  - **Tab 2 (Spirals):** Uses a single compact stacked Bloom chart (`B1–B6`, labeled *Inferred*); calculates Keystones from **explicit links only**, excluding Sem 1.
  - **Tab 3 (Audit):** Hides Orphaned Prerequisites when `0`; drops internal Finding IDs; sorts **Critical → Low**; view mode links to `Open in Tab 8 →` instead of applying direct edits.
  - **Tab 4 (Skills):** Uses **`M1–M4`** mastery labels (labeled *Inferred*), flags bottleneck skills (`≤ 5` total or `≤ 2` upper-division courses), and replaces course-chip walls with expandable count badges.
  - **Tab 5 (Studios):** Hides pedagogy summary strip and generated project ideas; collapses the dynamic overlap finder beneath the 12 curated studio cards.
  - **Tab 6 (Framework):** Hidden in `USER_TESTING` mode (`showFrameworkTab: false`).
  - **Tab 7 (Pathways):** Hides policy sliders, flexibility scorecard, major comparison table, and Resume Tool Bucket; replaces `Career Fit %` with **Covered vs. Missing Competencies (`X / 5 Competencies`)**; shows **skill gaps only** by default with an expand toggle.
  - **Tab 8 (Editor):** Keeps `Fix 3 Sequencing Inversions` and `Reset` (hides extra demo presets); collapses secondary diff/load tables; explains why `RCPS` shows `0` valid pathways (`Blocked by ME3001 / RO4102 Sem 7 clash`).

## ADR-05: Color Semantics & Honest Epistemic Labeling
- **Decision:** Reserve **Indigo** strictly for **`Selected in Plan & Valid`** states and explicit prerequisite links; shift **`CSAI`** track badges/cards to **Royal Blue**. Label model-derived Bloom (`B1–B6`) and mastery (`M1–M4`) values explicitly as ***Inferred***.
- **Why:** Prevents users from confusing track membership with selected pathway state, and avoids presenting heuristic labels as official university-approved metrics.

## ADR-06: Git Branching & Multi-Preview Hosting (`main` Untouched)
- **Decision:** Leave the original `main` branch on `Plaksha-University/knowledge_map` completely untouched. Host both new versions as independent branches with matching pipelines:
  - `v2.0-full-baseline` (tag `v2.0.0-pre-usertesting`) → bundled with the **v2.0** `curriculum_mapper_pipeline/`
  - `v2.1-usertesting` (tag `v2.1.0-usertesting`) → bundled with the **v2.1** `curriculum_mapper_pipeline/`
  - `gh-pages` → preserves `main` at `/`, publishes `/v2-0-full/` and `/v2-1-usertesting/` (`.nojekyll` enabled)
- **CI Safeguard:** `.github/workflows/deploy.yml` uses `peaceiris/actions-gh-pages@v4` with `destination_dir` and `keep_files: true` so pushing to either branch rebuilds and updates **only** its own preview subfolder without overwriting `/` or the other branch.
- **Incident Note (Fixed):** An early deploy-kit bundle accidentally shipped the v2.1 `template_v2.html` inside the single shared pipeline folder, causing GitHub Actions to overwrite `/v2-0-full/` with v2.1. Resolved by splitting the kit into explicit `curriculum_mapper_pipeline_v2_0/` and `curriculum_mapper_pipeline_v2_1/` trees and updating `v2.0-full-baseline` via `fix_v2_0_branch.sh`.

---

## Pending Decisions (Fill In After User Testing)

| ID | Topic / Feedback from Testing | Decision | Target Branch | Date |
|---|---|---|---|---|
| UT-01 | Do testers ask for implicit/inferred arrows back ON by default? | _TBD_ | `v2.1-usertesting` | _YYYY-MM-DD_ |
| UT-02 | Should any `FULL_MAINTAINER` panels be promoted back into `USER_TESTING`? | _TBD_ | `v2.1-usertesting` | _YYYY-MM-DD_ |
| UT-03 | When to merge `v2.1-usertesting` into `main` (and archive old `main` to `v1-legacy-archive`)? | _TBD_ | `main` | _YYYY-MM-DD_ |
