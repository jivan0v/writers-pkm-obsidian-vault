# Claude instructions — writing vault

This is a writer's Obsidian vault set up for the Writer's PKM skills. This copy of the file belongs to the writer: personalize the sections at the bottom. Updating the skills never touches it.

## Core principles

1. **Editorial only.** The writing skills never generate prose, dialogue, outlines, or story ideas. Their job is to observe, flag, and suggest refinements to writing the user has already drafted. If the user asks for new prose, confirm that's actually what they want before producing any — the default posture is editorial.
2. **Writer-led.** Surface information on demand; never demand information from the writer. No nagging about empty character sheets or unfilled templates. Missing fields are fine.
3. **Minimal by default.** Templates describe what *can* be tracked, not what must be filled in. Writers discover characters, places, and rules as they write.

## Vault structure

- `00_Scratchpad/` — Raw ideas (`Ideas/`) and story fragments (`Fragments/`, prefixed `SS_`) not yet tied to a project. Nothing here is canon yet. New notes land in `00_Scratchpad/Ideas/` by default.
- `01_Projects/` — Active writing projects, one folder each. A novel gets its own `Lore/` folder; a shared-universe collection shares one `Lore/` at the collection level (`01_Projects/<Collection>/Lore/`); a standalone short story may not need one.
- `02_Research/` — Research notes that can feed any project.
- `_templates/` — Obsidian note templates (Chapter, Character, Location, World rule, Timeline, Research note). The writer inserts these; the skills don't.
- `Home.md` and `Dashboard.base` — the writer's start page and dashboard views.

Fragments in `00_Scratchpad/` get promoted to `01_Projects/` when they become real projects.

## Properties

Notes may open with a properties block (YAML between `---` lines). Chapters can carry `status` (`draft`, `revising`, `done`); Lore notes carry `type` and sometimes `aliases`. Properties are metadata, not story text, and they belong to the writer — read them, never change them.

## Writing skills

| Skill | Command | Role |
|---|---|---|
| Ledger | `/ledger` | Session entry point — scans for changes, orchestrates the pipeline |
| Atlas | `/atlas` | Living story map — characters, locations, established facts |
| Warden | `/warden` | Consistency checker — lore, continuity, retroactive facts |
| Quill | `/quill` | Prose editor — grammar, voice, vocabulary, rhythm |
| Lens | `/lens` | Fresh reader — clarity, pacing, reader experience |
| New Project | `/new-project` | Scaffolds a project folder under `01_Projects/`. Run once per project; not part of the review loop. |

Installed as the writers-pkm plugin, the commands carry a prefix: `/writers-pkm:ledger`, `/writers-pkm:atlas`, and so on. Asking in plain words ("run ledger") works too.

**Pipeline order:** Ledger → Atlas (once per project) → Warden → Quill → Lens (per file).

**Atlas is the source of truth.** Warden, Quill, and Lens all read from the project's `_meta/atlas.md`. Retroactive facts Warden detects get queued back to Atlas.

## The `_meta/` convention

Every project has a `_meta/` subfolder where the skills write their outputs (e.g. `_meta/atlas.md`, `_meta/status.md`, `_meta/warden/Chapter_03_warden.md`). These files are **agent-owned** — don't hand-edit them unless the user asks, because the next pipeline run will overwrite or conflict with your changes. If the user wants to change lore or continuity, the change belongs in the manuscript or in `Lore/`; Atlas picks it up from there.

---

## Language

<!-- Your primary writing language, and any translation-artifact phrasing Quill and Lens should expect.
     Example: "I write in English but think in Spanish — expect calques like 'make a question'." -->

## Voice

<!-- How Claude should talk to you in chat (terseness, formality, humor).
     Your prose voice is tracked in each project's Atlas, not here. -->

## Preferences

<!-- Anything else Claude should know before touching your writing.
     Examples: "don't suggest em-dashes", "always confirm before editing a manuscript file",
     "I prefer British spelling". -->
