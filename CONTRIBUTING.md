# Contributing

Thanks for your interest. This is a small, opinionated project — a writer's PKM framework built around an Obsidian vault and six Claude skills. The bar for contributions is "does this make the writer's experience better without violating the core principles?" If yes, open an issue or a PR.

## Core principles (read first)

Every change has to respect these. They're load-bearing — they shape what the framework is and isn't.

1. **Editorial only.** The skills never generate prose, dialogue, outlines, premises, or story ideas. Their job is to observe, flag, and suggest refinements to writing the user has already drafted. Any feature that produces creative content for the writer is out of scope. (See the "Editorial-only guardrails" block at the top of every `SKILL.md`.)
2. **Writer-led.** The system never demands input from the writer. It surfaces information when asked, never nags. Empty fields are fine. Templates describe what *can* be tracked, not what must be filled in.
3. **Minimal by default.** Templates and schemas describe possibilities, not requirements. Don't add fields, sections, or steps that the writer must complete. Add gracefully-degrading defaults instead.

If a proposed change can't be done without breaking one of these, it doesn't belong here. Some interesting ideas have been parked in [docs/ROADMAP.md](docs/ROADMAP.md) under "Future considerations" for exactly this reason.

## Project layout (orientation)

- `plugin/skills/<skill>/SKILL.md` — the canonical source for each skill. **This is what you edit.** New Project also carries its `_meta/` stubs in `plugin/skills/new-project/templates/`.
- `plugin/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` — the plugin manifest and the marketplace entry that lets Claude install the plugin from this repo.
- `starter-vault/` — the vault writers copy with `make vault`, including the worked example project under `01_Projects/`, the dashboard, note templates and curated Obsidian settings.
- `docs/` — `USAGE.md` (the writer's handbook), `UPGRADING.md`, `ROADMAP.md`.
- `CHANGELOG.md` — what's shipped, in Keep-a-Changelog format.
- `scripts/check.py` — the structural lint behind `make check`.
- `AGENTS.md` — the bootstrap file for agents working on the framework; the root `CLAUDE.md` imports it.

Built files (`.skill` archives, the plugin zip, the vault zip) aren't committed. `make package` writes them to `dist/`, and the release workflow attaches them to each GitHub release.

## How to propose a change

### Bug fixes, typos, doc clarifications
Open a PR directly. Keep the diff minimal. Reference any related issue.

### New skill behavior or new skill
1. **Open an issue first.** Describe the use case, why existing skills don't cover it, and how it respects the three core principles. Wait for a thumbs-up before writing code — the maintainer may have context you don't.
2. If it's a roadmap item, link to the section. If it's not, propose adding it to the roadmap.
3. Once aligned, open a PR.

### Roadmap additions
Open an issue with a draft entry that follows the existing roadmap item shape: title, **Why** (the rationale), size estimate (S / M / L), and dependencies if any.

## Editing a skill

1. Edit `plugin/skills/<skill>/SKILL.md`.
2. Keep the **editorial-only guardrails block** at the top of the file. It's the structural enforcement of principle #1; later instructions don't override it.
3. The frontmatter `description:` field follows a four-part shape: (1) one sentence on what the skill does, (2) one sentence on when to invoke, (3) a quoted `Triggers:` list of phrases users might say, (4) a sequencing note where pipeline order matters. Tightness wins — Claude matches better against compact, structured descriptions.
4. **Frontmatter stays claude.ai-compatible.** Only `name`, `description`, `license`, `allowed-tools`, `metadata` and `compatibility` are allowed; claude.ai rejects a `.skill` upload with any other key. `make check` enforces this.
5. **`_meta/` files are agent-owned.** If your change makes a skill write to a file owned by another skill, that's a coupling — refactor instead.
6. **Don't hard-code vault paths.** Skills find the vault root as the folder that contains `01_Projects/` (see any skill's "Vault location" section). Paths are relative to it.
7. Test locally before committing. Load your working copy of the plugin for one session, in a throwaway vault, without touching your real install:

   ```bash
   make vault DEST=/tmp/test-vault
   cd /tmp/test-vault && claude --plugin-dir /path/to/your/clone/plugin
   ```

   For plain `/ledger` commands instead, `make install SKILLS_DIR=/tmp/test-skills` copies the skills into a sandbox folder.

   Don't open `starter-vault/` itself in Obsidian or run the pipeline inside it: Obsidian writes its own state files there, and test notes would end up in the repo. Work on a copy.

8. Run the checks before opening the PR (CI runs the same ones):

   ```bash
   make check
   claude plugin validate ./plugin && claude plugin validate .
   ```

## Updating documentation

**Every change updates documentation.** Skipping this is the most common gap in contributions, so before opening a PR, walk this checklist and update every file whose trigger condition is met.

| File | When to touch it |
|---|---|
| **`CHANGELOG.md`** | **Always**, for any user-visible change. Add an entry under `## [Unreleased]` (create that heading above the latest release if it isn't there) in `### Added` / `### Changed` / `### Fixed` / `### Removed`. Reference the ROADMAP item id at the end if applicable, e.g. `(ROADMAP 3.9)`. |
| **`docs/ROADMAP.md`** | If the change ships a roadmap item: remove it from its tier and add it to the Shipped table. |
| **`docs/USAGE.md`** | If any writer-facing behavior changes — new convention, new skill mode, new severity tier, new fallback message, new recipe, new vault file. The handbook must stay in sync with what the skills actually do. |
| **`README.md`** | If the install steps, the pipeline, or the "What's in your vault" / "What's in this repo" tables change. |
| **`docs/UPGRADING.md`** | If your change alters the format of files in writers' existing vaults (`status.md`, `atlas.md`, report schemas), or adds a vault-side file writers need to copy in by hand. Prefer teaching the skill to self-heal the old format; document the healing here. |
| **`AGENTS.md`** | If the repo layout, the skill set, or the working conventions change. |
| **`starter-vault/CLAUDE.md`** | Rare: vault structure changes or a core principle is clarified. Writers own their copies, so also say in UPGRADING what to change by hand. |

**Order matters:** update the docs in the same commit (or short series) as the code change. Don't batch documentation into a separate "docs catch-up" PR.

## Releasing

1. Move the `## [Unreleased]` entries in `CHANGELOG.md` under a new `## [X.Y.Z] - YYYY-MM-DD` heading.
2. Set the same version in `plugin/.claude-plugin/plugin.json`. `make check` fails if the two differ, and plugin users only receive an update when this version changes.
3. Merge to `main`, then tag it: `git tag vX.Y.Z && git push origin vX.Y.Z`. The release workflow checks the tag against `plugin.json`, builds the archives and publishes the GitHub release with that version's CHANGELOG notes.

## Commit messages

Short, imperative subject line. One blank line. Wrapped body explaining *why*, not *what* (the diff shows the what). Reference roadmap items when relevant. Example:

```
Add skip-zone marker convention (ROADMAP 3.9)

Three HTML-comment marker pairs let writers hide passages from editorial
review without affecting how the manuscript renders in Obsidian. Inside
a skipped region, the affected skills suspend all checks. Lens
deliberately does NOT honor markers — readers see whatever's on the page.
```

If you're including co-author trailers (for example when Claude contributed), keep them at the end of the message body.

## Style notes for SKILL.md files

- Markdown-only. No HTML except the skip-zone markers (`<!-- skip-start -->` etc.).
- Use the existing section ordering as a template: guardrails → role → invocation → output schema → edge cases.
- Prefer short, concrete examples over abstract description. Writers using these skills are looking for "what does this look like in practice."
- Match the voice of the existing skills — terse, instructional, no marketing tone.

## What this project doesn't want

To save everyone time, here are some change types that won't land:

- **AI-drafted prose features** — humanizers, prose generators, dialogue suggestions. Out of scope per principle #1.
- **Required fields in templates or properties** — anything that adds friction to a writer who just wants to draft. Out of scope per principles #2 and #3.
- **Per-skill configuration that has to be set before first use** — defaults must be sensible. Configuration is opt-in.
- **Community-plugin dependencies in the starter vault** — Obsidian doesn't install them for the writer, so the vault has to work on core plugins alone. Recommending optional plugins in the docs is fine.
- **External service integrations** (cloud storage, Linear, Notion, etc.) without a clear writer-facing benefit. The vault is local-first.
- **Heavy test suites** — overkill for a solo project. `make check`, `claude plugin validate` in CI, and the tag-driven release workflow are the intended ceiling; behavioral skill tests wait until a second contributor appears.

## Questions?

Open an issue with the `question` label. Maintainer response time isn't guaranteed but is usually within a few days.
