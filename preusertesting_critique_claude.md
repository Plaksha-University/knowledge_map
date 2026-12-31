# Knowledge Map: what to cut per tab before user testing

Nov 18, 2026 · @Raghav Awasty

Each component below is listed because it neither drives a decision nor communicates something important. The eight tabs stay as they are. This is based on the v2.0 documentation, not the live screen.

## Header

- **Cut the Active Courses and Prerequisite Links counters.** They are inventory. Keep the clash counter, linked to Tab 3, and the Modified Scenario badge.

## Tab 1: Map

- **Cut the Active Selection Banner.** It restates what the drawer shows one glance to the right.
- **Cut "Show All 116 Raw Syllabus Files".** It is a provenance check for whoever maintains the catalogue, not something a map reader acts on.
- **Cut the "Detailed Cards" toggle.** The drawer already gives the concept detail for the course you care about.
- **Turn implicit (dashed amber) arrows off by default.** They are 70% of the edges and the least certain; make them opt-in.
- **Collapse Tools, Audit Notes and Studio Bridges in the drawer.** Prerequisites, unlocks and concepts are what people open it for.
- **Hide the semester-move control.** It belongs to edit mode. The map and the other tabs stay view-only, and Tab 8 is the one place the catalogue changes.

## Tab 2: Spirals and depth

- **Cut the seven-column timelines inside the accordions.** They redraw the map. Keep a one-line description per thread and the "Trace on Map" button.
- **Shrink the Bloom bars to one compact chart.** It carries one message, and with one coarse label per course it can't support "proves".
- **Keep the keystone grid, but drop the explicit vs implicit link breakdown.** The transitive unlock count is the message. Compute it over explicit links only and leave out Semester 1 courses, which unlock everything by position.

This is the thinnest tab once trimmed. That is a sign it may belong inside another profile later.

## Tab 3: Audit

Everything here earns its place. Two small trims:

- **Hide the Orphaned Prerequisite section when it is empty**, which it is at baseline.
- **Drop the Finding ID from the card face** and sort by severity by default.
- **Show the one-click repair buttons only in edit mode.** In view mode the linter reports clashes; fixing them is a Tab 8 action.

## Tab 4: Skills

- **Replace the per-row course chips with a count that expands on click.** Twenty rows of chips is the busy part; the levels are the message.
- **Flag rows taught by one or two courses.** The tab promises to show these single points of failure but currently leaves the reader to find them.

## Tab 5: Studios

- **Cut the pedagogy summary strip.** Six counters, no decision.
- **Cut the "Proposed Shared Project Idea" from the finder.** It is generated text on top of keyword overlap, and faculty will judge the whole tab by its weakest suggestion.
- **Collapse the dynamic finder under the 12 curated cards.** They answer the same question, and the curated ones are more credible for a first test.

## Tab 6: Framework

- **Cut the pipeline overview, CLI guide and methodology cards.** They are documentation for maintainers.
- **Hide the tab and move the three export buttons to the header.** Exports are all that remains once the documentation is gone.

## Tab 7: Pathways

- **Cut the policy sliders** (courses per semester, required major courses, cross-track toggle). They are committee levers, not planning inputs. Keep Primary Major and the presets.
- **Cut the flexibility scorecard and major comparison table.** Combination counts don't help anyone choose a course, and Tab 8 already shows pathway validity.
- **Cut the Resume Tool Bucket.**
- **Replace Career Fit % with covered and missing competencies.** The percentage implies a precision the mapping doesn't have.
- **Collapse the 20-card skill profile to show only gaps.**

## Tab 8: Editor

- **Cut the "Add Linear Algebra & Networks" and "Merge Cryptography" presets.** They demonstrate the tool. Keep "Fix 3 Sequencing Inversions" and Reset.
- **Collapse the Semester Load shift and the pathway diff table.** The four delta cards, change log and clash alerts answer "did my edit break anything?"

## Across all tabs

- **Mark inferred content as inferred.** Implicit links, Bloom levels, overlap % and career fit are derived by the pipeline, not stated in a syllabus. Label them so they are not read as catalogue fact.
- **Rename one of the two "L" scales.** Bloom runs L1–L6 in Tab 2 and mastery runs L1–L4 in Tabs 4 and 7, with different meanings.
- **Give indigo one meaning.** It currently marks an explicit link, Bloom L3–L4 and "in plan and valid".
- **Replace a bare "0%" for RCPS pathway validity with the cause.** Show "blocked by the ME3001 / RO4102 clash" wherever validity appears; a bare 0% reads as the model being wrong.
- **Make the Modified Scenario badge hard to miss in view mode.** Edits made in Tab 8 change what every other tab shows.

## Implementation suggestion

Hide these behind a per-component visibility config instead of deleting them. Testers will ask for some of them back, and the same config becomes the user profiles later.
