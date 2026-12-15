# Upgrading

How to bring an existing setup up to the current version. Written for writers, not developers.

## From a vault inside the repo (before 0.2.0)

Before 0.2.0, your vault lived inside your clone of this repo, at `Obsidian/Working Title/`, and `make install` copied the skills into `~/.claude/skills/`. Now the skills install as a plugin and your vault lives wherever you like. Nothing in the format of your manuscripts, `Lore/` notes or `_meta/` files changed.

Do these steps in order: the vault moves out **before** you pull.

1. **Save your `CLAUDE.md` edits.** If you filled in the Language, Voice or Preferences sections of the repo's `CLAUDE.md`, copy them somewhere, then undo your edits with `git restore CLAUDE.md`. That file now holds notes for contributors, so pulling over your edits would stop with a conflict.

2. **Move your vault out of the repo.** Quit Obsidian, move `Obsidian/Working Title/` to wherever you keep your writing (such as `~/Documents/Writing`), and open it again with **Open folder as vault**. This has to happen before you pull: the update removes the files the repo used to ship inside that folder — the example project and the `.obsidian/` settings files — and you don't want that happening inside your live vault. Move the folder rather than copy it: a copy gets new file times, so your first `/ledger` run would flag every file as pending (harmless, but noisy).

3. **Pull.**

   ```bash
   cd <your-clone>
   git pull
   ```

   Git now ignores `Obsidian/`, so if anything is left there, it can't be committed by accident.

4. **Pick up the new vault files.** Copy these from the repo's `starter-vault/` into your vault:
   - `CLAUDE.md` — then paste your Language, Voice and Preferences sections back in at the bottom. This copy is yours; updates never touch it.
   - `Home.md` and `Dashboard.base` — the start page and the dashboard views.
   - `_templates/` — note templates. In Obsidian, set **Settings → Templates → Template folder location** to `_templates`.

   Then make sure **Bases**, **Templates** and **Properties** are on under **Settings → Core plugins**. You can also compare your `.obsidian/app.json` and `core-plugins.json` with the starter vault's, but there's no need to copy them.

5. **Switch the skills to the plugin.** Remove the copies `make install` made (see the note on customized skills below first), then install the plugin in a Claude Code session:

   ```bash
   cd ~/.claude/skills && rm -rf ledger atlas warden quill lens new-project
   ```

   ```text
   /plugin install writers-pkm --marketplace jivan0v/writers-pkm-obsidian-vault
   ```

   Commands become `/writers-pkm:ledger`, `/writers-pkm:atlas`, and so on. If you'd rather keep plain `/ledger`, skip both commands and run `make install` again instead — it now copies from `plugin/skills/`. Don't keep both, or every skill loads twice.

6. **Restart Claude Code in your vault folder** (or open the folder in a new Cowork task) and run `/ledger`.

## Updating later

- **Plugin:** updates arrive through the marketplace. Turn on auto-update for it under `/plugin` → **Marketplaces**, or choose **Update marketplace** there when a release comes out. On claude.ai, use **Check for updates** or **Sync automatically**.
- **`make install`:** `git pull`, `make install`, then restart Claude Code.
- **Your vault:** never touched by an update. When a release adds vault-side files, such as a new template or dashboard view, [CHANGELOG.md](../CHANGELOG.md) says so and you can copy them from `starter-vault/` or the release's `writers-vault.zip`.

## What updates itself

The `_meta/` files in your projects are agent-owned, and the updated skills know how to modernize them. You don't need to edit anything by hand:

- **`status.md`** — Ledger upgrades entries to minute-precision timestamps (`YYYY-MM-DD HH:MM`) as it rewrites them. Old date-only entries are treated conservatively: any file modified on its recorded date counts as pending. **Expect your first `/ledger` run after upgrading to flag more files than usual** — that's deliberate, not a bug. Let the pipeline run once and the statuses settle.
- **`atlas.md`** — Atlas normalizes legacy header vocabulary (e.g. `Shared-Universe Short` → `Shared-Universe Collection`) on its next update. Your facts, characters, and voice profiles are untouched.
- **Warden / Quill / Lens reports** — regenerated wholesale on the next review of each file, in the current format. Old reports aren't migrated — they're simply replaced when each file is next reviewed.

Your manuscripts, `Lore/` files, and scratchpad are never touched by an upgrade. Only `_meta/` changes, and only through the skills.

## What needs a human decision

**1. You customized your installed skills.** Removing them or running `make install` again replaces the copies in `~/.claude/skills/` — including any personal edits you made there (a tweaked description, a changed threshold). Before you do, check what you'd lose:

```bash
diff -r ~/.claude/skills/quill plugin/skills/quill
```

If you have customizations, re-apply them on top of the new sources in a clone (`plugin/skills/<skill>/SKILL.md`), then use `make install`, or load your copy with `claude --plugin-dir ./plugin`. Per-project config like `_meta/quill/config.yml` is not affected — only the skill files themselves.

**2. You hand-edited `_meta/` files.** The skills will overwrite manual edits on their next run, same as always. If you wrote something in an `atlas.md` or `status.md` that matters, move it into the manuscript or `Lore/` before running the pipeline — Atlas picks it up from there.

## What's new in 0.2.0 for writers

- **A dashboard.** `Home.md` shows your chapters with their status, the latest agent reports and your scratchpad; `Dashboard.base` adds Lore and Recently edited views.
- **Note templates.** Chapter, Character, Location, World rule, Timeline and Research note, through Obsidian's *Insert template* command.
- **Properties.** Give a chapter a `status` (`draft`, `revising`, `done`) and it shows up on the dashboard. Give a character `aliases` and Atlas matches those names too. The skills skip properties when they read and never change them.
- **Your vault, anywhere.** Rename it, move it, keep several. The skills find the vault from the folder you're working in.

Earlier changes are in [CHANGELOG.md](../CHANGELOG.md).

## If something looks wrong

If a report or status file looks mangled after an upgrade, delete it and re-run the relevant skill; every `_meta/` file can be regenerated from your manuscript and `Lore/`. If you're working from a clone, `make check` verifies the skills and starter vault are intact.
