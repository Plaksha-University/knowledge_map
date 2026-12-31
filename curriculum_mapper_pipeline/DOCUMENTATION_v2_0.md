# Plaksha University — Curriculum Knowledge Mapping System (v2.0)
## Complete Process Documentation & Page-by-Page Component Reference Guide

---

## Part 1: End-to-End Process & 5-Stage Pipeline Architecture

The Plaksha Curriculum Knowledge Mapping System transforms raw, heterogeneous course syllabus documents across Semesters 1 to 7 into a verified, interactive curriculum intelligence platform. The system is engineered as a **reproducible 5-stage Python pipeline (`curriculum_mapper_pipeline/`)** that compiles into a **zero-backend, single-file interactive web application (`plaksha_curriculum_knowledge_map.html`)**, accompanied by canonical JSON and CSV audit exports.

### Stage 0: Epistemic Framework & Ontology Schema (`pipeline/s00_framework_schema.py`)
Defines the foundational rules and taxonomies used consistently across every stage:
1. **Six Academic Tracks (`TRACK_SCHEMA`):**
   - `FOUND` — Freshmore Foundation (Semesters 1–3 common core)
   - `CSAI` — Computer Science & Artificial Intelligence
   - `DSEB` — Data Science, Economics & Business
   - `RCPS` — Robotics & Cyber-Physical Systems
   - `BSE` — Biological Systems Engineering
   - `ETHUM` — Entrepreneurship, Design & Humanities
2. **Revised Bloom's Taxonomy Cognitive Tiers (`BLOOM_LEXICON`):**
   - `L1-L2` (*Remember & Understand*): Foundational conceptual literacy and definitions.
   - `L3-L4` (*Apply & Analyze*): Hands-on mathematical, algorithmic, and experimental problem-solving.
   - `L5-L6` (*Evaluate & Create*): System architecture, research synthesis, and capstone creation.
3. **20-Competency SFIA / ABET Skill Matrix (`SKILL_TAXONOMY`):**
   - Tracks 20 core competencies across Technical & Programming, AI & Machine Learning, Quantitative & Analytical, Robotics & Cyber-Physical, Bioengineering & MedTech, Systems & Security, Entrepreneurship & Business, and Humanities/Design.
4. **8 CPC Career Role Profiles (`CPC_CAREER_ROLES`):**
   - Maps required competency clusters, key industry tools, and core Plaksha courses to 8 target career paths (*AI/ML Engineer, Data Scientist & Quantitative Economist, Full-Stack/Cloud/Security Architect, Robotics & Autonomous Systems Engineer, Bioinformatics & MedTech Engineer, AI/Tech Product Manager & Founder, Strategy/Finance/Policy Consultant, and Interdisciplinary R&D Fellow*).

---

### Stage 1: Multi-Format Syllabus Extraction (`pipeline/s01_extract_syllabi.py`)
Ingests raw syllabus documents from the `Sem 1` through `Sem 7` folders:
- **Multi-Format Parsing:** Reads both Microsoft Word (`.docx` via `python-docx`, extracting body paragraphs and structured syllabus tables) and PDF (`.pdf` via `pypdf`) files across all **116 raw syllabus files**.
- **4-Parameter Metadata Extraction:** Extracts course codes, titles, credit structures (`L-T-P`), instructors, learning depth (`bloom`), **Core Concepts Taught (`concepts`)**, **Prerequisites (`explicit_prereqs`, `implicit_prereqs`, `ghost_prereqs`)**, **Tools & Frameworks (`tools`)**, and **Collaborative Pedagogy (`collab`)**.

---

### Stage 2: Canonical Catalog Organization, Deduplication & Mutation Engine (`pipeline/s02_organize_catalog.py`)
Reconciles the 116 raw syllabus files into **101 unique canonical courses** and powers the live "What-If" mutation engine:
1. **Cross-Semester Dual-Offering Reconciliation (10 Courses):**
   - Identifies courses whose syllabus files appear in two adjacent semester folders (such as `AI3001 Deep Learning` in Sem 5 & 6, `AI3022 NLP` in Sem 5 & 6, `AI3103 Computer Vision` in Sem 5 & 6, `AI3105 Reinforcement Learning` in Sem 6 & 7, `ME2001`, `DS3004`, `RO3002`, `BE3105`, `CS4102`, `BE4102`).
   - Merges them into a single canonical course node while retaining an `all_sems` flexible window badge (`S5/S6` or `S6/S7`).
2. **Same-Semester Duplicate Consolidation (5 Pairs):**
   - Merges redundant syllabus files in the same semester (`FM214`, `CP2003`, `BE3002`, `SCICOMM`, `AI4102`) into clean canonical records while allowing users to toggle **"Show All 116 Raw Syllabus Files"** on Tab 1 whenever auditing raw files.
3. **4-Operator Curriculum Mutation Engine:**
   - Supports **Add (`➕`)**, **Remove (`🗑️`)**, **Modify (`✏️`)**, and **Semester Move (`↔️`)** both from the command line (`--move`, `--remove`, `--mutations`) and interactively in **Tab 8**.

---

### Stage 3: Epistemic DAG Matching, Topological Linter, Pathway Combinatorics & Co-Teaching Engine (`pipeline/s03_match_and_audit.py`)
Constructs the directed acyclic graph $G = (V, E)$ and runs four automated analytical engines:
1. **Two-Layer Dependency Graph (`240 Edges`):**
   - **73 Explicit Prerequisite Edges:** Formal course dependencies stated directly in syllabus documents.
   - **167 Implicit Concept-Overlap Edges:** Mathematical, algorithmic, or domain dependencies where a later course relies on concepts taught in an earlier course without listing its course code.
2. **Topological DAG Linter:**
   - Verifies that for every prerequisite link $(u \to v)$, $\text{Sem}(u) < \text{Sem}(v)$.
   - Automatically flags the **3 active sequencing clashes** in the baseline catalog:
     - **Clash 1 (`CSAI`):** `CS2022 Design & Analysis of Algorithms` (Sem 4) requires `CS2001 Discrete Mathematics` (also placed in Sem 4).
     - **Clash 2 (`DSEB`):** `EC3004 Monetary Economics` (Sem 5) requires `EC2002 Macroeconomics` (also placed in Sem 5).
     - **Clash 3 (`RCPS`):** `RO4102 Legged Robotics` (Sem 7) requires `ME3001 Advanced Engineering Mechanics` (also placed in Sem 7, blocking strict RCPS pathways).
3. **Combinatorial Pathway & Flexibility Simulator:**
   - Evaluates all combinations of upper-division courses across Semesters 4–7 for each B.Tech major (`CSAI`, `DSEB`, `RCPS`, `BSE`), computing **Menu Choice %**, **Raw Major Combinations**, **Prerequisite-Valid Major Sequences**, **Validity Rate %**, and **Total Major + Elective Pathways**.
4. **Same-Semester Co-Teaching & Shared-Project Finder:**
   - Scans all pairs of courses scheduled in the same semester to calculate their overlap in software/hardware tools, core concept keywords, and compounding threads—identifying where instructors can run joint projects or combined labs to reduce student workload.

---

### Stage 4: Visualizer & Reproducible Artifact Builder (`pipeline/s04_build_visualizer.py`)
Compiles the verified graph into three standalone artifacts in `dist/`:
1. `plaksha_curriculum_knowledge_map.html` — The zero-backend, 8-tab interactive web application.
2. `curriculum_knowledge_graph.json` — Complete machine-readable knowledge graph.
3. `curriculum_matrix_audit.csv` — 101-row spreadsheet audit matrix for committee review.

---

## Part 2: Page-by-Page & Component-by-Component UI Reference Guide

### Global Top Header Bar (Visible Across All Tabs)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Live Catalog Summary Strip** | Dynamic counters for **Active Courses** (`101` baseline), **Prerequisite Links** (`240` total: `73` required + `167` topic links), and **Active Sequencing Clashes** (`3` baseline). | Gives an instant health check of the whole curriculum and updates live whenever you add, remove, or move courses in Tab 8. |
| **Active Edits Badge** | An amber indicator badge (`Modified Scenario`) that appears only when catalog modifications are active. | Tells you immediately whether you are viewing the original baseline catalog or a modified "What-If" scenario. |
| **8-Tab Navigation Bar** | One-click tab switchers for **Tabs 1–8** (with **Tab 8: Curriculum Editor** highlighted in green). | Separates exploration, auditing, student planning, and faculty editing so no single screen becomes visually overloaded. |

---

### Tab 1: Interactive Curriculum Map (`view-map`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Track Filter Pills** | Color-coded buttons for **All Tracks**, **Foundation (`FOUND`)**, **CS & AI (`CSAI`)**, **Data Science & Econ (`DSEB`)**, **Robotics & CPS (`RCPS`)**, **Bio Systems (`BSE`)**, and **Ventures & Humanities (`ETHUM`)**. | Isolates a single major or pillar across all 7 semesters so you can see how that track's courses are distributed by year. |
| **Search Box & Spiral Thread Selector** | A keyword search bar (by course code, title, instructor, concept, or tool) plus a dropdown of the **6 Multi-Semester Compounding Threads**. | Lets you either find a specific course/topic immediately or light up one end-to-end learning thread (e.g., *Math & Optimization* or *Robotics & Control*) across Semesters 1–7. |
| **Progressive View Toggles** | Three checkboxes: **Detailed Cards**, **Flagged Courses Only**, and **Show All 116 Raw Syllabus Files**; plus the **Minimize / Open Details Drawer** button. | Keeps the default map clean and compact (course code + title only), while letting you reveal concept previews, audit alerts, or the 15 duplicate/dual-semester syllabus files on demand. |
| **Active Selection Banner** | A status bar above the map showing the currently clicked course, how many **Prerequisites** it needs, how many **Downstream Courses** it unlocks, and how many **Same-Semester Studio Partners** it has. | Summarizes a course's structural footprint in one sentence before you even read the side panel. |
| **7-Semester Swimlane Grid & SVG Dependency Arrows** | Seven vertical columns (`Sem 1` to `Sem 7`) containing color-coded course cards, with curved SVG arrows drawn dynamically on hover or click (**solid indigo** = explicit prerequisite; **dashed amber** = implicit topic prerequisite; **red** = out-of-order sequencing clash). | Shows the chronological flow of the degree: what must be taken before a class, what that class unlocks in later semesters, and whether any prerequisite link points backward in time. |
| **Collapsible Course Inspector Drawer** | A right-hand slide-out panel (collapsible anytime for a full-width map) showing the clicked course's **Credits, Track, Instructor, Bloom's Level, Quick Semester-Move Control, Upstream Prerequisites, Downstream Unlocked Courses, Core Concepts, Tools/Frameworks, Audit Notes, and Same-Semester Studio Bridges**. | Acts as the single "source of truth" dossier for any course—combining its syllabus contents, its graph connections, and a 1-click dropdown to test moving it to another semester. |

---

### Tab 2: Compounding Spirals & Learning Depth (`view-spirals`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Semester Cognitive Depth Bars (`Sem 1`–`Sem 7`)** | Seven stacked progress bars breaking down each semester's courses into **L1–L2 Remember & Understand** (sky blue), **L3–L4 Apply & Analyze** (indigo), and **L5–L6 Evaluate & Create** (purple). | Proves whether the curriculum increases in rigor over time—showing the shift from `100%` foundational in Sem 1 to `100%` applied in Sem 3 and `73%` advanced design/creation in Sem 7. |
| **Top 8 Keystone Courses Grid** | A ranked leaderboard of the 8 highest-leverage courses in the catalog, showing **Total Transitive Courses Unlocked** and **Direct Outgoing Links** (explicit vs. implicit). | Identifies the "load-bearing pillars" of the university (such as `FM111`, `FM116`, `FM121`, `FM133`, `AI3011`) where weak student mastery will bottleneck the largest number of future classes. |
| **6 Collapsible Spiral Thread Accordions** | Expandable 7-column timelines for each core domain thread (*Mathematical & Algorithmic Foundations, AI & Machine Intelligence, Econometrics & Decision Science, Cyber-Physical & Robotics, Biological Systems, Design & Venture Creation*), with a **Trace on Map →** button. | Explains *how* ideas compound semester by semester (e.g., how Sem 1 Calculus and Python evolve into Sem 4 Machine Learning and Sem 7 Autonomous Systems) rather than treating courses as isolated silos. |

---

### Tab 3: Syllabus & Topological Audit (`view-gaps`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Live Topological DAG Linter Banner** | A real-time diagnostic header listing every active **Sequencing Clash** (where a course requires a prerequisite taught in the same or a later semester) and **Orphaned Prerequisite** (where a required course was deleted), with 1-click **Move Course → Sem X** repair buttons. | Gives curriculum committees an automated rule-checker that catches impossible prerequisite schedules and lets them fix each clash with a single click. |
| **Category & Severity Filters** | Two dropdowns filtering the 28 baseline syllabus findings by **Category** (*Ghost Prerequisites, Unstated Prerequisites, Sequencing Misalignments, Content Redundancies, Catalog Governance, Constructive Alignment*) and **Severity** (*Critical, High, Medium/Low*). | Lets academic leadership focus on high-priority catalog blockers first (like missing prerequisite courses or 70% overlapping courses) vs. minor syllabus template formatting issues. |
| **28 Diagnostic Finding Cards** | Structured audit cards showing **Finding ID, Severity, Category, Affected Semester(s), Problem Description, Concrete Fix Recommendation**, and clickable course chips. | Provides an itemized, actionable checklist for syllabus cleanup—telling faculty *what* is wrong, *which* courses are affected, and *how* to fix it. |

---

### Tab 4: Student Skills & Competency Matrix (`view-skills`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Mastery Level Legend (`0` to `L4`)** | Color key defining **0: None**, **L1: Exposure**, **L2: Foundation**, **L3: Practitioner**, and **L4: Mastery**. | Sets a clear scale for how deeply a technical or professional skill is practiced in any given semester. |
| **20-Skill × 7-Semester Progression Table** | A 20-row matrix covering all technical, quantitative, robotics, bioengineering, systems, venture, and design skills across **Sem 1–7**, alongside clickable chips for every **Active Contributing Course**. | Answers two critical questions: *When do students actually build each skill?* and *Which skills have a "single point of failure" (taught by only 1–2 electives)?* Updates dynamically if courses are moved or removed. |

---

### Tab 5: Collaborative Studios & Co-Teaching Finder (`view-collab`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Collaborative Pedagogy Summary Strip** | Six summary counters showing how many courses use **Hands-On Hardware/Wet-Labs**, **Team Capstone Projects**, **Case Studies & Simulations**, **Grand Challenge Studios**, **Fieldwork & Interviews**, and **Peer Seminars**. | Gives a bird's-eye view of *how* courses are taught and assessed across the university beyond traditional lectures. |
| **12 Curated CDIO Joint Studio Cards** | Semester-filterable cards (`CB01`–`CB12`) showing **Participating Courses**, **Shared Concepts**, and a **Joint Studio Activity Blueprint**. | Provides ready-made blueprints for multi-course studio integration (such as combining Sem 1 Calculus and Python into one computational lab, or Sem 2 Design Thinking, Makerspace, and Communication into one prototype pitch). |
| **Dynamic Co-Teaching & Shared-Project Finder** | An automated scanner (filterable by **Cross-Major** vs. **Within-Major**) that inspects all courses in the same semester and surfaces pairs with high overlap, showing **Overlap %**, **Both Course Cards & Instructor Names**, **Shared Tools**, **Shared Concepts**, and a **Proposed Shared Project Idea**. | Helps faculty members teaching in the same semester spot overlapping tools (like Python, MATLAB, PyTorch, or CAD) and co-design a single joint project so students aren't overloaded with duplicate assignments. |

---

### Tab 6: Framework, Pipeline Architecture & Data Exports (`view-framework`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **One-Click Data Export Bar** | Three download buttons: **Export Knowledge Graph (`JSON`)**, **Export Catalog & Audit (`CSV`)**, and **Export Curriculum Change Diff (`JSON`)**. | Lets anyone export the current state of the curriculum (including any live edits made in Tab 8) into spreadsheets or JSON files for committee reports and accreditation. |
| **5-Stage Python Pipeline Overview & CLI Guide** | Visual cards for `00_framework_schema.py` through `04_build_visualizer.py` plus copy-ready terminal commands. | Documents how the underlying codebase works so future developers or teaching assistants can re-run the pipeline whenever new `.docx` or `.pdf` syllabi are added. |
| **6-Layer Methodology Cards** | Six concise cards explaining **Ingestion, Ontological Extraction, Epistemic DAG Modeling, Spiral Compounding, Topological Diagnostics, and Flexibility/Career Synthesis**. | Explains the academic and analytical rules behind the tool for faculty governance and external reviewers. |

---

### Tab 7: Student Pathway, Flexibility & CPC Career Simulator (`view-pathways`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Career Pathway Preset Loader & Policy Sliders** | A dropdown of **5 Sample 4-Year Career Presets** (*AI Architect, FinTech Economist, Robotics Engineer, MedTech Biologist, Deep-Tech Founder*) plus sliders for **Primary Major**, **Courses per Semester (4–6)**, **Required Major Courses per Semester (2–4)**, and a **Cross-Track Prerequisite Toggle**. | Lets academic advisors and students test both individual degree plans and university-wide credit rules (e.g., seeing how changing from 3 to 2 required major courses per semester expands elective freedom). |
| **4-Card Flexibility Scorecard & Major Comparison Table** | Live KPI cards and a 4-major comparison table (`CSAI`, `DSEB`, `RCPS`, `BSE`) showing **Track Courses Offered**, **Menu Choice %**, **Raw Major Combinations**, **Prerequisite-Valid Sequences**, **Validity Rate %**, **Full Major + Elective Pathways**, and **Structural Bottlenecks**. | Quantifies exactly how much freedom students have in each major—and proves how a single mis-scheduled prerequisite (like `ME3001` in Sem 7 for `RCPS`) drops valid major sequences to `0%` until fixed. |
| **7-Semester "Build-My-Degree" Course Picker** | An interactive 7-column course grid where clicking any course adds or removes it from the student's plan, with live badges: **Solid Indigo (`✓`)** = In Plan & Valid; **Red (`⚠`)** = In Plan but Missing Prereq; **Green Border (`🔓`)** = Unlocked & Ready to Take; **Locked (`🔒`)** = Missing Upstream Prereq. | Gives students and advisors a visual degree-planning worksheet that prevents registration mistakes by showing which electives are unlocked and which prerequisites are missing. |
| **CPC Career Role Matcher (Bottom-Up & Top-Down)** | • **Left (Bottom-Up):** Ranks all **8 CPC Career Roles** by live **Career Fit %** based on the student's chosen courses.<br>• **Right (Top-Down):** Shows **Required Competency Clusters**, **Completed Courses**, **Accumulated Resume Tool Bucket**, and **1-Click `+ Add` Buttons for Missing Recommended Electives**. | Connects academic course selection directly to career readiness—answering both *"What jobs do my current courses prepare me for?"* (Bottom-Up) and *"What electives should I add to become a Robotics or ML Engineer?"* (Top-Down). |
| **Graduating Student Skill Profile** | A 20-card competency grid showing the student's peak mastery level (`None` to `L4 Mastery`) and progress bar for each skill based on their selected courses. | Shows the student's personal graduating skill transcript and highlights any competency gaps before graduation. |

---

### Tab 8: Curriculum Editor & Ripple-Effect Change Studio (`view-editor`)

| Component | What It Displays | Information It Brings to the Page |
| :--- | :--- | :--- |
| **Action 1: Edit, Move Semester (`↔️`), or Retire Course Form** | A course selector dropdown paired with editable fields for **Semester (`1`–`7`)**, **Track**, **Bloom's Depth**, and **Explicit Prerequisite IDs**, plus **Save** and **Remove Course** buttons. | Lets faculty test moving an existing course earlier/later, changing its prerequisites, or retiring it from the catalog. |
| **Action 2: Introduce New Course (`➕`) Form** | Input fields for **Course Code, Title, Target Semester, Track, Bloom's Depth, Upstream Prerequisites, Downstream Courses Unlocked**, and **Primary Skill Contributed**. | Lets faculty test inserting a brand-new course into any semester and wiring it into both upstream prerequisites and downstream courses. |
| **1-Click Curriculum Reform Presets** | Three instant scenario buttons: **Fix 3 Sequencing Inversions**, **Add Missing Linear Algebra & Computer Networks**, and **Merge Duplicate Cryptography Courses** (plus **Reset to Baseline**). | Demonstrates the impact of the top recommended catalog reforms in one click without manual typing. |
| **Live Ripple-Effect & Before-vs-After Impact Dashboard** | A real-time comparison dashboard showing: **4 Delta KPI Cards** (*Active Courses, Sequencing Clashes, Orphaned Prereqs, Valid Major Sequences*), **Active Change Log**, **Live Clash & Orphan Alerts**, **Semester Load & Choice Ratio Shift (`Sem 1`–`Sem 7`)**, and the **Major-by-Major Pathway Validity Diff Table (`Baseline` vs. `New` vs. `Net Change Δ`)**. | Shows the exact ripple effect of any curriculum edit across the entire university—telling faculty immediately whether their proposed change broke downstream courses, overloaded a semester, or unlocked hundreds of new valid graduation paths. |
