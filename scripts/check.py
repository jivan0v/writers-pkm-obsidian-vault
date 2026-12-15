#!/usr/bin/env python3
"""Structural lint for the writers-pkm repo. Run it with `make check`; CI runs it too.

Standard library only. PyYAML is used for Dashboard.base when it's installed.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["ledger", "atlas", "warden", "quill", "lens", "new-project"]
# Frontmatter keys claude.ai accepts when a .skill archive is uploaded.
ALLOWED_SKILL_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
STALE_SKILL_TEXT = ["Working Title", "(PKM)", "repo root", "_skill-sources", "templates/Lore"]
VAULT_ROOT_FILES = {"CLAUDE.md", "Home.md", "Dashboard.base"}
VAULT_OBSIDIAN_FILES = {"app.json", "core-plugins.json", "templates.json"}
VAULT_TEMPLATES = ["Chapter", "Character", "Location", "World rule", "Timeline", "Research note"]
DOCS = ["README.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "CONTRIBUTING.md", "LICENSE",
        "docs/USAGE.md", "docs/UPGRADING.md", "docs/ROADMAP.md"]

failures = []


def fail(msg):
    failures.append(msg)
    print(f"FAIL  {msg}")


def ok(msg):
    print(f"OK    {msg}")


def load_json(rel):
    path = ROOT / rel
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"{rel} is missing")
    except json.JSONDecodeError as err:
        fail(f"{rel} is not valid JSON ({err})")
    return None


def frontmatter_keys(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    return [line.split(":", 1)[0] for line in text[4:end].splitlines()
            if re.match(r"^[A-Za-z_-]+:", line)]


def frontmatter_value(text, key):
    match = re.search(rf"^{re.escape(key)}:\s*(.*)$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def check_plugin():
    start = len(failures)
    plugin = load_json("plugin/.claude-plugin/plugin.json")
    market = load_json(".claude-plugin/marketplace.json")
    if not plugin or not market:
        return None
    name, version = plugin.get("name"), plugin.get("version", "")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fail(f"plugin.json version {version!r} is not MAJOR.MINOR.PATCH")
    entries = [p for p in market.get("plugins", []) if p.get("name") == name]
    if len(entries) != 1:
        fail(f"marketplace.json must list the plugin {name!r} exactly once")
    elif entries[0].get("source") != "./plugin":
        fail("marketplace.json entry source must be \"./plugin\"")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    released = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.MULTILINE)
    if not released:
        fail("CHANGELOG.md has no released version heading like '## [0.2.0] - YYYY-MM-DD'")
    elif released.group(1) != version:
        fail(f"plugin.json version {version} doesn't match the latest CHANGELOG release {released.group(1)}")
    if len(failures) == start:
        ok(f"plugin {name} {version}: manifest, marketplace entry and CHANGELOG agree")
    return name


def check_skills():
    start = len(failures)
    skills_dir = ROOT / "plugin/skills"
    found = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    if found != sorted(SKILLS):
        fail(f"plugin/skills has {found}, expected {sorted(SKILLS)} (update SKILLS in scripts/check.py and the Makefile)")
    for skill in SKILLS:
        path = skills_dir / skill / "SKILL.md"
        if not path.exists():
            fail(f"{skill}: SKILL.md missing")
            continue
        text = path.read_text(encoding="utf-8")
        keys = frontmatter_keys(text)
        if keys is None:
            fail(f"{skill}: no frontmatter block")
            continue
        if frontmatter_value(text, "name") != skill:
            fail(f"{skill}: frontmatter name doesn't match the folder name")
        if "description" not in keys:
            fail(f"{skill}: frontmatter description missing")
        extra = set(keys) - ALLOWED_SKILL_KEYS
        if extra:
            fail(f"{skill}: frontmatter keys {sorted(extra)} would be rejected by claude.ai skill upload")
        if "guardrails (read first)" not in text.lower():
            fail(f"{skill}: editorial-only guardrails block missing")
        for stale in STALE_SKILL_TEXT:
            if stale in text:
                fail(f"{skill}: stale reference {stale!r}")
    # Ownership contracts: only Ledger writes status.md; Warden never edits atlas.md.
    for skill in ("warden", "quill", "lens"):
        if "Update `_meta/status.md`" in (skills_dir / skill / "SKILL.md").read_text(encoding="utf-8"):
            fail(f"{skill}: non-Ledger skill must not update _meta/status.md")
    if re.search(r"update the \*\*review status\*\*.*atlas\.md",
                 (skills_dir / "warden/SKILL.md").read_text(encoding="utf-8")):
        fail("warden: Warden must report completed re-checks, not update atlas.md")
    for stub in ("atlas.md", "status.md"):
        if not (skills_dir / "new-project/templates/_meta" / stub).exists():
            fail(f"new-project: bundled stub templates/_meta/{stub} missing")
    if len(failures) == start:
        ok(f"{len(SKILLS)} skills: frontmatter, guardrails, ownership contracts, bundled stubs")


def check_vault():
    start = len(failures)
    vault = ROOT / "starter-vault"
    for rel in ["00_Scratchpad/Ideas", "00_Scratchpad/Fragments", "01_Projects", "02_Research", "_templates"]:
        if not (vault / rel).is_dir():
            fail(f"starter-vault/{rel}/ missing")
    root_files = {p.name for p in vault.iterdir() if p.is_file() and p.name != ".DS_Store"}
    for missing in sorted(VAULT_ROOT_FILES - root_files):
        fail(f"starter-vault/{missing} missing")
    for stray in sorted(root_files - VAULT_ROOT_FILES):
        fail(f"starter-vault/{stray} is not part of the starter vault (personal file?)")
    obsidian = {p.name for p in (vault / ".obsidian").iterdir() if p.name != ".DS_Store"}
    for stray in sorted(obsidian - VAULT_OBSIDIAN_FILES):
        fail(f"starter-vault/.obsidian/{stray} is per-user Obsidian state; don't ship it")
    for name in sorted(VAULT_OBSIDIAN_FILES):
        load_json(f"starter-vault/.obsidian/{name}")
    templates = load_json("starter-vault/.obsidian/templates.json") or {}
    if not (vault / templates.get("folder", "")).is_dir() or not templates.get("folder"):
        fail("templates.json must point at an existing templates folder")
    app = load_json("starter-vault/.obsidian/app.json") or {}
    if app.get("newFileLocation") == "folder" and not (vault / app.get("newFileFolderPath", "")).is_dir():
        fail("app.json newFileFolderPath must be an existing folder")
    core = load_json("starter-vault/.obsidian/core-plugins.json") or {}
    for plugin_id in ("bases", "templates", "properties"):
        if core.get(plugin_id) is not True:
            fail(f"core-plugins.json must enable {plugin_id}")
    for name in VAULT_TEMPLATES:
        if not (vault / "_templates" / f"{name}.md").exists():
            fail(f"starter-vault/_templates/{name}.md missing")
    # Dashboard views referenced from Home.md must exist.
    base_text = (vault / "Dashboard.base").read_text(encoding="utf-8")
    try:
        import yaml  # optional
        views = [v["name"] for v in yaml.safe_load(base_text)["views"]]
    except ImportError:
        views = re.findall(r"^\s+name:\s*(.+)$", base_text, re.MULTILINE)
    except Exception as err:  # malformed YAML
        fail(f"Dashboard.base doesn't parse ({err})")
        views = []
    for view in re.findall(r"!\[\[Dashboard\.base#([^\]]+)\]\]", (vault / "Home.md").read_text(encoding="utf-8")):
        if view not in views:
            fail(f"Home.md embeds Dashboard view {view!r}, which Dashboard.base doesn't define")
    if len(failures) == start:
        ok("starter vault: structure, settings, templates, dashboard views")


def check_docs():
    start = len(failures)
    for rel in DOCS:
        if not (ROOT / rel).exists():
            fail(f"{rel} missing")
    link = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
    md_files = [ROOT / rel for rel in DOCS if rel.endswith(".md")]
    md_files += sorted((ROOT / ".github").rglob("*.md"))
    md_files += [ROOT / "starter-vault/Home.md", ROOT / "starter-vault/CLAUDE.md"]
    checked = 0
    for md in md_files:
        if not md.exists():
            continue
        text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.DOTALL)
        text = re.sub(r"`[^`\n]*`", "", text)  # inline code
        for target in link.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            checked += 1
            if not (md.parent / path).exists():
                fail(f"{md.relative_to(ROOT)}: broken link to {target}")
    if "/Obsidian/" not in (ROOT / ".gitignore").read_text(encoding="utf-8").split():
        fail(".gitignore must keep the old in-repo vault location /Obsidian/ ignored")
    if len(failures) == start:
        ok(f"docs present, {checked} relative links resolve")


def main():
    check_plugin()
    check_skills()
    check_vault()
    check_docs()
    if failures:
        print(f"\nmake check failed: {len(failures)} problem(s).")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
