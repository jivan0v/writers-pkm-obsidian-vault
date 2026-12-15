# Agent bootstrap — writers-pkm framework

Context for any agent working on this repository. Read it before changing anything. For what has shipped and what's next, read [CHANGELOG.md](CHANGELOG.md) and [docs/ROADMAP.md](docs/ROADMAP.md); this file deliberately doesn't repeat them, so it can't drift out of date against them.

---

## 1. What this project is

A framework for fiction writers who draft in Obsidian:

- The **`writers-pkm` plugin** (`plugin/`): six Claude skills — `/ledger`, `/atlas`, `/warden`, `/quill`, `/lens`, `/new-project` — that observe and refine the writer's manuscripts. Writers install it in Claude Code, Cowork or claude.ai through the marketplace file at `.claude-plugin/marketplace.json`, or copy the skills with `make install`.
- A **starter vault** (`starter-vault/`) that writers copy out with `make vault` or download as `writers-vault.zip`. Writers never work inside this repo; their vault is their own.

Public, MIT-licensed: https://github.com/jivan0v/writers-pkm-obsidian-vault

## 2. Non-negotiable principles

These override anything else. If a request conflicts with these, stop and ask the user.

1. **Editorial only.** Skills never generate prose, dialogue, outlines, or story ideas. They observe, flag, and suggest refinements to writing the user has already drafted. If asked for new prose, confirm before producing any — default posture is editorial.
2. **Writer-led.** Surface information on demand; never demand information from the writer. No nagging about empty character sheets or unfilled templates. Missing fields are fine.
3. **Minimal by default.** Templates and properties describe what *can* be tracked, not what must be filled in. Writers discover characters, places, and rules as they write.
4. **Context-aware, not rigid.** The long-term direction is adaptive review depth, not running every agent on every file every time.

Each `SKILL.md` opens with a "read first" guardrails block enforcing these mechanically — don't strip those.

## 3. Repository layout

```
writers-pkm-obsidian-vault/
├── AGENTS.md                       ← this file (the root CLAUDE.md imports it)
├── CLAUDE.md                       ← contributor instructions for Claude
├── README.md                       ← install, quick start, what's where
├── CHANGELOG.md                    ← shipped changes, by version
├── CONTRIBUTING.md                 ← principles, editing skills, docs checklist, releasing
├── LICENSE                         ← MIT
├── Makefile                        ← make vault / install / package / clean / check
├── .claude-plugin/marketplace.json ← marketplace "writers-pkm-obsidian-vault" → ./plugin
├── plugin/                         ← the writers-pkm plugin
│   ├── .claude-plugin/plugin.json  ← name, version (semver; must match CHANGELOG)
│   └── skills/
│       ├── ledger/SKILL.md
│       ├── atlas/SKILL.md
│       ├── warden/SKILL.md
│       ├── quill/SKILL.md
│       ├── lens/SKILL.md
│       └── new-project/
│           ├── SKILL.md
│           └── templates/_meta/{atlas.md,status.md}   ← stubs the skill copies
├── starter-vault/                  ← what writers get
│   ├── CLAUDE.md                   ← writer-facing session rules; the writer's to personalize
│   ├── Home.md, Dashboard.base     ← start page and Bases views
│   ├── _templates/                 ← Obsidian note templates (Chapter, Character, …)
│   ├── .obsidian/                  ← exactly app.json, core-plugins.json, templates.json
│   ├── 00_Scratchpad/{Ideas,Fragments}/
│   ├── 01_Projects/Example - A City That Forgets/   ← worked example with sample reports
│   └── 02_Research/
├── docs/                           ← USAGE.md (handbook), UPGRADING.md, ROADMAP.md
├── scripts/check.py                ← the lint behind make check
└── .github/                        ← issue/PR templates; workflows/check.yml, workflows/release.yml
```

## 4. The skill pipeline

| Skill | Command | Role |
|---|---|---|
| **Ledger** | `/ledger` | Session entry point. Scans for changes since last run, maintains `_meta/status.md` per project, can orchestrate the whole pipeline. |
| **Atlas** | `/atlas` | Living story map — characters, locations, world rules, established facts, retroactive facts. **Source of truth** for the others. |
| **Warden** | `/warden` | Continuity / lore / timeline consistency check. Reports inconsistencies against Atlas; queues retroactive facts back to Atlas. |
| **Quill** | `/quill` | Prose-level editor — grammar, voice, vocabulary, rhythm, show-don't-tell. Never touches plot or continuity. |
| **Lens** | `/lens` | Fresh-reader pass — clarity, pacing, emotional landing. Reads Atlas only as a table of contents, *not* as a source — represents the reader. |
| **New Project** | `/new-project` | Outside the pipeline. Scaffolds a project under `01_Projects/` from its bundled stubs, then hands off to Atlas. No prose. |

**Pipeline order:** Ledger → Atlas (once per project) → Warden → Quill → Lens (per file). Installed as the plugin, the commands are `/writers-pkm:<skill>`; Ledger invokes the others under whichever name is installed.

## 5. The `_meta/` convention (critical)

Every project has a `_meta/` subfolder where skills write their outputs:

- `_meta/atlas.md` — Atlas's living map
- `_meta/status.md` — Ledger's per-project status
- `_meta/warden/Chapter_03_warden.md`, `_meta/quill/...`, `_meta/lens/...` — per-file reports
- `_meta/atlas_history.md` — versioned fact history

**These files are agent-owned.** Don't hand-edit them unless the user explicitly asks. The next pipeline run will overwrite or conflict with manual edits. If the user wants to change lore or continuity, the change belongs in the **manuscript** or in **`Lore/`** — Atlas picks it up from there.

## 6. Vault rules the skills rely on

- **Vault root** = the folder that contains `01_Projects/`: the working folder, or one found up to two levels down (older clones kept it at `Obsidian/<name>/`). Never hard-code a vault path; `make check` fails on the old ones.
- **Properties are metadata.** Skills skip a note's YAML properties when reading, don't count them in ¶ numbering, and never edit them. Atlas uses Lore `aliases` when matching names.
- **Templates.** New Project's `_meta/` stubs ship inside the skill (`${CLAUDE_SKILL_DIR}/templates/`). Lore note templates live in the vault's `_templates/` and are inserted by the writer.
- **Core plugins only.** The starter vault relies on Bases, Templates and Properties; it ships no community plugins and no per-user Obsidian state.
- **Personalization** (Language / Voice / Preferences) lives at the bottom of the vault's `CLAUDE.md`, which belongs to the writer. Updates never overwrite it.

## 7. Working conventions

- **Edit `plugin/skills/<skill>/SKILL.md`.** Skill frontmatter may only use `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility` — claude.ai rejects other keys on upload.
- **Verify before done:** `make check` after any change to skills, the starter vault, docs, or repo structure. It also runs in CI, along with `claude plugin validate` and a test `make package`.
- **Test in a copy:** `make vault DEST=/tmp/test-vault`, then `claude --plugin-dir <clone>/plugin` inside it. Never open `starter-vault/` itself in Obsidian.
- **Documentation:** the checklist in [CONTRIBUTING.md](CONTRIBUTING.md#updating-documentation) is canonical. Update docs in the same commit as the change.
- **Releasing:** see [CONTRIBUTING.md](CONTRIBUTING.md#releasing). The version lives in `plugin.json` and the CHANGELOG heading; a `vX.Y.Z` tag publishes the release.
- Each completed roadmap item ships as a single commit (or short series). Scope any **L**-sized item into sub-tasks first.
- Commit messages: short imperative subject, body explains *why*, reference `(ROADMAP X.Y)` if applicable, and end with a `Co-Authored-By:` trailer naming Claude when Claude contributed.

## 8. Quick start for an incoming agent

1. Working on the framework: this file plus [CONTRIBUTING.md](CONTRIBUTING.md).
2. Asked to run the skills on someone's writing: that happens in the writer's vault, not here. The vault's own `CLAUDE.md` applies there.
3. If the user is starting a new project, route them to `/new-project`; do not scaffold by hand.
4. Never write into `_meta/` outside of a skill run. Never generate prose without explicit confirmation.
5. When in doubt: **observe and flag, don't generate**.
