# Roadmap

Open work for the Writer's PKM framework. Anyone following the project can see what's coming and propose additions through issues or PRs. When an item ships, it moves out of this file and into [CHANGELOG.md](../CHANGELOG.md); the [Shipped](#shipped) table below keeps the old numbers findable.

Items are grouped by tier. Each has a short rationale, a rough size (**S** ≤ half a day, **M** a day or two, **L** a week or more), and dependencies where relevant.

---

## Guiding principles

Every enhancement in this roadmap has to respect these:

1. **Editorial only.** The pipeline never generates prose, dialogue, outlines, or story ideas. Its job is to observe, flag, and suggest refinements to writing the user has already drafted.
2. **Writer-led.** The system never blocks progress. It surfaces information on demand; it does not demand information from the writer.
3. **Minimal by default.** Templates and schemas describe what can be tracked, not what must be filled in. Writers discover characters, places, and rules as they write — the framework supports that, it does not force completeness.
4. **Context-aware assistant, not rigid pipeline.** The long-term direction is a system that adapts to where the writer is in the process, not one that runs every agent on every file every time.

---

## Where things stand

- Six skills — Ledger, Atlas, Warden, Quill, Lens and New Project — packaged as the `writers-pkm` plugin for Claude Code, Cowork and claude.ai, with `make install` as a fallback.
- A starter vault that `make vault` copies anywhere: a Home page, a Bases dashboard, note templates with properties, curated Obsidian settings, and a worked example project.
- Tag-driven GitHub releases with the skill archives, the plugin zip and the starter vault zip attached.

Known limitations this roadmap still addresses: the pipeline is all-or-nothing, Ledger still relies on timestamp-based detection, and shared-universe writing has only structural support so far.

---

## Tier 2 — Pipeline flexibility

Make the pipeline match how writing actually happens — not every file needs every agent every session.

### 2.1 Pipeline Modes — M
**Why:** The current fixed order (Ledger → Atlas → Warden → Quill → Lens) assumes every session is a full audit. In practice a writer wants: a quick continuity check during drafting, a polish pass before showing a friend, a full audit before a milestone. Ledger gets mode support:

- **Draft Mode** — Atlas only. Light, fast, non-intrusive.
- **Continuity Pass** — Atlas + Warden.
- **Polish Pass** — Quill + Lens.
- **Full Audit** — everything.

Writers stay in control of the depth of review. Quill's review modes already have a dormant hook for this (Polish Pass → `polish`, Continuity Pass → `drafting`, Full Audit → `polish`).

### 2.2 Warden: options-based output with impact scope — S
**Why:** Current Warden output has one suggested resolution. Upgrade to: exact conflict + 2–3 resolution options + explicit impact scope (which chapters/scenes are affected by each option). Transforms Warden from "flagger" into "actionable editorial assistant." Still editorial — offering continuity fixes is not generative.

### 2.3 `/wrap` — session-end skill — S
**Why:** `/ledger` is the entry ritual. There's no exit ritual. `/wrap` summarizes what was written this session, notes loose ends for next time, updates a session log, and optionally commits to the writer's own repo. Makes sessions feel complete and hands off context cleanly to the next one.

### 2.4 Ledger dashboard refinement — S
**Why:** Ledger already tracks status, changes, and pending work. Its report can feel more like a dashboard: what changed, what's pending by agent, what's blocked, what the next best step is. Not a new skill — a presentation upgrade to Ledger's existing output.

### 2.5 Acknowledgement convention — S
**Why:** Re-running the pipeline on the same file re-flags every minor item the writer already decided to keep. After two or three runs the system becomes nag-shaped. Each finding gets a stable id (skill + file + a hash of the issue title and paragraph anchor); the writer marks ids "acknowledged" in `_meta/<skill>/_acknowledged.md`; on re-run, agents skip acknowledged ids unless the source passage they reference has changed. Cross-skill (Warden, Quill, Lens). Most acknowledgements will be `Question`-tier Warden flags.

---

## Tier 3 — Atlas and skill refinements

Sharpen the existing skills without expanding scope.

### 3.1 Temporal awareness + voice evolution — S
**Why:** Atlas records facts with "Established Ch.X" and maintains `atlas_history.md` but voice profiles and character traits are static. In long novels characters grow — their voice, knowledge, and behavior legitimately evolve. Atlas should version voice/trait entries by chapter range so Quill doesn't flag a developed character's changed speech as inconsistency.

### 3.2 Short-story vs novel handling alignment — S
**Why:** All five review skills mention both forms but hand-off logic is uneven — Ledger treats short stories as single units, Atlas structures their `_meta/` slightly differently, Lens applies different scrutiny. Align the conventions across all skills so the distinction is consistent.

### 3.3 Output file accumulation policy — S
**Why:** Skill sources don't specify whether `_meta/warden/Chapter_03_warden.md` is overwritten per run or appended. Over time `_meta/` either loses history or gets cluttered. Pick a policy (suggested: overwrite current, archive previous to `_meta/<skill>/_archive/<date>/`).

### 3.4 Multi-language personalization pattern — S
**Why:** Translation-artifact awareness for non-native-English writers is a real need, but nothing language-specific belongs in the skills. Add a clean, generic pattern: the writer declares a `writing-support-languages` list in the Language section of their vault's `CLAUDE.md`; Quill and Lens reference it instead of hard-coding any language.

### 3.5 Ledger reliability fixes, remainder — S
**Why:** Two small but real gaps in Ledger's change detection. (Type-field trust and minute-precision timestamps already shipped.)
- **Content-hash change detection.** Mtime-based detection breaks on `git checkout`, file moves, or vault copies — files appear "changed" when they aren't. Store a hash of each tracked file alongside its last-run date and compare hashes.
- **Deletion handling.** The spec is silent on what happens when a tracked file is deleted. Ledger should detect the absence, ask whether to drop the row or archive its reports under `_meta/<skill>/_archive/`, and never silently lose review history.

### 3.6 Atlas watermark + incremental ingest — M
**Why:** Atlas re-reads every chapter and every Lore/ file on every run. For long novels this is expensive. Record `last fully ingested through: Ch.7 (date)` in `atlas_history.md`; subsequent runs ingest only changed/new chapters. `Lore/` is always re-read (it's the canonical source and small). Uses the same content-hash mechanism as 3.5.
**Depends on:** 3.5.

### 3.11 Lens reader-experience refinements — S
**Why:** Two upgrades to Lens's report shape, both reader-grounded.
- **First / last impression sections.** Opening and ending carry disproportionate weight in real reading. Add `## First impression` and `## Last impression` sections — first-person reactions to the opening and closing 1–2 paragraphs respectively. Already permitted under Lens's first-person allowance.
- **Genre signaling check.** Readers form genre expectations from the first page. If the chapter contradicts those early signals (a comic opening that pivots to horror with no setup, etc.), that's a Lens finding. Add as an explicit evaluation axis under Clarity.

### 3.12 Atlas moments index for Lens — S
**Why:** Lens's long-novel memory simulation is mechanical (read the previous 2–3 chapters in full, skim earlier). Real readers remember what *surprised* them. Have Atlas export a tiny `_meta/atlas_moments.md` — paragraph anchors only, no content (e.g. `Ch.4 ¶12 — first reveal of magic system`). Lens uses it as a navigation index, the same way it already uses Atlas for first-introductions. Stays principle-safe: Lens still reads the actual prose.
**Depends on:** 3.6 (watermark, so generation stays incremental).

---

## Tier 4 — Obsidian leverage

### 4.4 Session log / daily notes integration — M
**Why:** A writer tracking daily practice wants word count, what they worked on, what's next. Obsidian daily notes + a session-log template + `/wrap` output = automatic session tracking. Pair `/wrap` with this so each session produces a dated log entry, and add a Bases view over the logs.
**Depends on:** 2.3.

---

## Tier 5 — Shared universe architecture

Support writers with multiple stories in the same world.

### 5.1 `03_Universe_Atlas/` with dual ingestion — M
**Why:** Atlas is strictly per-project today. Writers with shared universes (multiple short stories in one world) have no single source of truth for shared characters and rules. Add a top-level `03_Universe_Atlas/` folder; when Ledger runs, Atlas and Warden ingest facts from both the project's local `Lore/` *and* the universe-level folder. **Conflict handling:** flag conflicts for the writer to resolve; never override silently — some divergence is intentional (alternate timelines, "what if" stories).

### 5.2 Promotion pipeline — S
**Why:** When a local character or rule becomes permanent to the broader universe, "promotion" is just moving the `.md` file from the project's `Lore/` up to `03_Universe_Atlas/`. Elegant because it uses Obsidian's file-centric nature — no new machinery. Document the move as a convention and offer a helper.
**Depends on:** 5.1.

---

## Tier 6 — Public repo polish

### 6.8 Submit the plugin to Anthropic's directory — S
**Why:** Listing the plugin in Anthropic's directory lets writers find and add it from claude.ai and Cowork without knowing the repo. Needs a square plugin icon (`claude plugin validate` flags it as missing) and a pass through the directory's review.

---

## Shipped

The full record is in [CHANGELOG.md](../CHANGELOG.md). Numbers are kept so old commits and issues still make sense.

| Item | Shipped in |
|---|---|
| 1.1 Editorial-only guardrails · 1.2 `/new-project` · 1.3 Optional-everything templates · 1.4 Worked example · 1.5 Install via `make` · 1.6 `/new-project` polish | 0.1.0 |
| 2.6 Warden severity + timeline · 2.7 Quill review modes | 0.1.0 |
| 3.5 Ledger type trust + minute timestamps (partial) · 3.7 Warden no longer writes `atlas.md` · 3.8 Empty-Atlas fallbacks · 3.9 Skip-zone markers · 3.10 Quote-anchored findings | 0.1.0 |
| 6.1 README diagram · 6.2 CONTRIBUTING · 6.4 Issue/PR templates · 6.5 Skill descriptions · 6.6 Atlas path diagram · 6.7 USAGE handbook | 0.1.0 |
| 4.1 Properties + dashboards (Bases instead of Dataview) · 4.2 Curated `.obsidian/` settings (core plugins instead of community ones) · 4.3 Note templates (core Templates instead of Templater) | 0.2.0 |
| 6.3 Versioning: semver in `plugin.json`, tagged releases, versioned CHANGELOG (no per-skill `version` field — claude.ai rejects unknown frontmatter keys) | 0.2.0 |
| Plugin packaging, starter vault outside the repo, release workflow | 0.2.0 |

---

## Future considerations (not planned, maybe later)

Noticed during planning; not committed. Listed so we don't forget.

- **Research folder (`02_Research/`) integration** — no skill currently consults it; the right approach isn't clear yet. Parked until a use case sharpens.
- **Reader Profiles for Lens** (Fast / Detail-Oriented / Genre-Savvy) — interesting, possibly premature. A single competent reader is what Lens provides; revisit if a specific need appears.
- **Automated skill tests** — verify skills still behave after edits. `claude plugin eval` can now run eval suites against the plugin, which makes this cheaper than it was; worth revisiting when a second contributor appears.
- **External source import** (Scrivener, Google Docs, plain text) — onramp for writers with existing drafts. Bigger project than it sounds.
- **AI-assisted drafting support** — if the framework ever embraces AI-drafted passages, a humanizer-style skill would belong in the public set. Currently out of scope per principle #1.

---

## Working method

Tackle one tier at a time. Inside a tier, do lowest-dependency items first. For any **L** item, spend a session scoping it into sub-tasks before implementation.

Each completed item ships as a single commit (or a short series) with a CHANGELOG entry, and moves from this file into the Shipped table.
