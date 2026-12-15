# Writer's PKM for Obsidian

A personal knowledge management setup for fiction writers: an Obsidian vault plus six Claude skills that help keep long-form fiction consistent, well-edited, and readable. The skills review and flag what you've written. They never write prose for you.

If you write novels or short stories — especially across multiple projects or a shared universe — this gives you a ready-made vault, a dashboard of your manuscript, and five editorial agents that know how to work together.

> **New here?** Read the **[Writer's Handbook](docs/USAGE.md)**. It walks through your first session, every skill, every convention, and recipes for common situations.

## Get started

You need [Obsidian](https://obsidian.md) and Claude: Claude Code, or Cowork in the Claude desktop app.

### 1. Install the skills

**Claude Code** (2.1.275 or later) — in a session, run:

```text
/plugin install writers-pkm --marketplace jivan0v/writers-pkm-obsidian-vault
```

**claude.ai or Cowork** — go to **Customize → Plugins → Add → Add marketplace**, enter `jivan0v/writers-pkm-obsidian-vault`, then add **writers-pkm** from the list.

Plugin commands carry the plugin's name: `/writers-pkm:ledger`, `/writers-pkm:atlas`, and so on. You can also just ask ("run ledger"). If you'd rather type plain `/ledger` in Claude Code, clone this repo and run `make install` instead of installing the plugin.

Updates: Claude Code doesn't auto-update third-party marketplaces unless you turn it on. Run `/plugin`, open **Marketplaces**, select this one, and turn on auto-update (or choose **Update marketplace** when a release comes out). On claude.ai, use **Check for updates** on the plugin, or turn on **Sync automatically**.

### 2. Create your vault

Download **[writers-vault.zip](https://github.com/jivan0v/writers-pkm-obsidian-vault/releases/latest/download/writers-vault.zip)** from the latest release and unzip it wherever you keep your writing. Rename the folder if you like. Or, from a clone of this repo:

```bash
make vault DEST="$HOME/Documents/Writing"
```

Open the folder in Obsidian with **Open folder as vault**. The vault is yours from here on: updating the skills never touches it.

### 3. Run a session

Start Claude Code in the vault folder (or open the folder in Cowork) and run `/ledger`. It tells you what changed since the last run and offers to run the review pipeline. In Obsidian, `Home.md` shows your manuscript at a glance and the latest reports.

Before you start on your own writing, browse the worked example at `01_Projects/Example - A City That Forgets/`: three short chapters with a populated Atlas, Lore notes, and sample Warden, Quill, and Lens reports. Delete it, along with the two example notes in `00_Scratchpad/`, when you're ready.

## The skill pipeline

Five skills, each with a specific role in the editorial pipeline.

```mermaid
flowchart LR
    L([/ledger]) --> A([/atlas])
    A --> W([/warden])
    W --> Q([/quill])
    Q --> Le([/lens])
    W -. retroactive facts .-> A
```

Atlas is the source of truth — Warden, Quill, and Lens all read from it. Warden's retroactive findings flow back to Atlas on the next run.

| Skill | Command | Role |
|---|---|---|
| **Ledger** | `/ledger` | Session entry point — scans for changes since last run, maintains `status.md` per project, can orchestrate the whole pipeline |
| **Atlas** | `/atlas` | Living story map — characters, locations, active threads, world rules, retroactive facts |
| **Warden** | `/warden` | Consistency checker — continuity, lore, timeline, retroactive impact |
| **Quill** | `/quill` | Prose editor — grammar, voice, vocabulary, rhythm, show-don't-tell |
| **Lens** | `/lens` | Fresh reader — clarity, pacing, emotional landing, what a first-time reader actually experiences |

**Pipeline order:** Ledger → Atlas (once per project) → Warden → Quill → Lens (per file).

A sixth skill sits outside the pipeline:

| Skill | Command | Role |
|---|---|---|
| **New Project** | `/new-project` | Scaffolds a fresh project under `01_Projects/` — asks for title and type, creates `_meta/` (and `Lore/` for novels and collections), then hands off to Atlas. No prose, no plot — just folders. |

With the plugin, each command takes the `writers-pkm:` prefix (`/writers-pkm:new-project`).

### How they fit together

- **Atlas** is the source of truth. Warden, Quill, and Lens all read from `_meta/atlas.md`.
- **Warden** reports inconsistencies against Atlas. Retroactive facts it detects get queued back to Atlas.
- **Quill** never touches plot or continuity. It's strictly prose-level.
- **Lens** deliberately doesn't read lore or Atlas as a source — only as a table of contents. It represents the reader.
- **Ledger** tracks which files have been reviewed by which agent and when, so you know what's pending.

Each project has a `_meta/` subfolder where Atlas, Warden, Quill, and Lens write their outputs (e.g. `_meta/warden/Chapter_03_warden.md`). Ledger owns per-file review status in `_meta/status.md`; Atlas owns only the retroactive re-check queue inside that file.

## What's in your vault

| Path | What it's for |
|---|---|
| `Home.md` | Start page: manuscript status, latest agent reports, scratchpad |
| `Dashboard.base` | Bases views: Manuscript, Lore, Agent reports, Scratchpad, Recently edited |
| `00_Scratchpad/` | Raw ideas (`Ideas/`) and story fragments (`Fragments/`, prefixed `SS_`). Nothing here is canon yet. New notes land here by default. |
| `01_Projects/` | One folder per novel, short story, or collection, with `_meta/` for agent output and `Lore/` where it applies |
| `02_Research/` | Research notes that feed any project |
| `_templates/` | Note templates — Chapter, Character, Location, World rule, Timeline, Research note — for Obsidian's *Insert template* command |
| `CLAUDE.md` | What Claude reads at the start of each session. Fill in the Language, Voice, and Preferences sections at the bottom. |

Everything runs on Obsidian's core plugins, so there's nothing extra to install. If the dashboard doesn't render, check that **Bases** is on under Settings → Core plugins, or update Obsidian. Community plugins writers often add: Longform (assembling a manuscript), Novel word count, and Typewriter Mode.

## What's in this repo

| Path | Purpose |
|---|---|
| `plugin/` | The `writers-pkm` Claude plugin: one `skills/<name>/SKILL.md` per skill. New Project also carries its `_meta/` stubs. |
| `.claude-plugin/marketplace.json` | Lets Claude install the plugin straight from this repo |
| `starter-vault/` | The vault that `make vault` and `writers-vault.zip` hand out |
| `docs/` | [USAGE.md](docs/USAGE.md) (writer's handbook), [UPGRADING.md](docs/UPGRADING.md), [ROADMAP.md](docs/ROADMAP.md) |
| `Makefile` | `make vault`, `make install`, `make package`, `make check` — run `make help` for the list |
| `scripts/check.py` | The structural lint behind `make check` (CI runs it too) |
| `AGENTS.md`, `CLAUDE.md` | Context for agents working on the framework itself |

## Upgrading from an earlier version

If your vault still lives inside a clone of this repo at `Obsidian/Working Title/`, read [docs/UPGRADING.md](docs/UPGRADING.md) **before you pull**. It has you move the vault out first, so the update can't remove anything from it, then pick up the new dashboard and templates.

## Customizing

Your vault's `CLAUDE.md` is the main place to customize: your writing language, how you want Claude to talk to you, house rules. The skills themselves are intentionally generic. To change one, edit `plugin/skills/<skill>/SKILL.md` in a clone, then try it with `claude --plugin-dir ./plugin` (or `make install` for plain commands).

`make package` builds `dist/`: one `.skill` archive per skill (for uploading a single skill to claude.ai), the plugin zip, and the starter vault zip. Each GitHub release attaches the same files.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for project philosophy, how to propose changes, and conventions for editing skills, updating the changelog, and writing commit messages.

## License

MIT. See [LICENSE](LICENSE). Attribution is appreciated — a link back to the original repo is enough.
