<!-- Thanks for the PR. Keep this short — the diff already shows the *what*. Use this template to explain the *why* and confirm the principle check. -->

## What this PR does

<!-- One paragraph. -->

## Related

<!-- Issue number if any. ROADMAP item id if applicable (e.g. ROADMAP 3.9). -->

Closes #

## Principle check

For changes that touch a skill or add behavior. Skip if this is purely docs / typos / tooling.

- [ ] **Editorial only** — no prose generation, no story content
- [ ] **Writer-led** — no required input, no nags, no blocking
- [ ] **Minimal by default** — sensible defaults, opt-in configuration

## Checklist

**Code / build:**
- [ ] Skill changes made in `plugin/skills/<skill>/SKILL.md`
- [ ] `make check` passes (and `claude plugin validate ./plugin` if you have Claude Code)
- [ ] Tested in a throwaway vault (`make vault DEST=/tmp/test-vault`, then `claude --plugin-dir <clone>/plugin`)

**Documentation** (see [CONTRIBUTING.md → Updating documentation](https://github.com/jivan0v/writers-pkm-obsidian-vault/blob/main/CONTRIBUTING.md#updating-documentation) for triggers):
- [ ] `CHANGELOG.md` — entry added under `## [Unreleased]` (always required for user-visible changes)
- [ ] `docs/ROADMAP.md` — item moved to the Shipped table (if this ships a roadmap item)
- [ ] `docs/USAGE.md` — updated if any writer-facing behavior changed (new convention, mode, severity tier, recipe, vault file)
- [ ] `README.md` — updated if install steps, the pipeline, or the "What's in your vault / this repo" tables changed
- [ ] `docs/UPGRADING.md` — updated if writers' existing vault files change format or need a manual step
- [ ] `AGENTS.md` — updated if the repo layout, skill set, or working conventions changed
- [ ] `starter-vault/CLAUDE.md` — updated if vault structure or a core principle changed (rare)

## Notes for reviewer

<!-- Optional. Anything you want me to look at specifically, edge cases you considered, or follow-up work. -->
