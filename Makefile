SKILLS_DIR ?= $(HOME)/.claude/skills
SKILLS := ledger atlas warden quill lens new-project
DIST := dist
# Expand a leading ~ ourselves: zsh (the macOS default shell) leaves it alone in DEST=~/...
VAULT_DEST := $(patsubst ~%,$(HOME)%,$(DEST))

.PHONY: help vault install package clean check

help:
	@echo "Writer's PKM — make targets"
	@echo ""
	@echo "  make vault DEST=<folder>  Copy the starter vault to <folder> (it must be new or empty)"
	@echo "  make install              Copy the six skills into $(SKILLS_DIR) for plain /ledger commands"
	@echo "                            (override with: make install SKILLS_DIR=/path)"
	@echo "  make package              Build dist/: one .skill per skill, the plugin zip, the starter vault zip"
	@echo "  make clean                Remove dist/"
	@echo "  make check                Lint the plugin, skills, starter vault and docs (CI runs this too)"
	@echo ""
	@echo "Most people install the plugin instead of running make install. See README.md."

vault:
	@if [ -z "$(VAULT_DEST)" ]; then echo 'Usage: make vault DEST="$$HOME/Documents/Writing"'; exit 1; fi
	@if [ -e "$(VAULT_DEST)" ] && [ -n "$$(ls -A "$(VAULT_DEST)" 2>/dev/null)" ]; then \
		echo "Not copying: $(VAULT_DEST) already exists and isn't empty."; exit 1; fi
	@mkdir -p "$(VAULT_DEST)"
	@cp -R starter-vault/. "$(VAULT_DEST)/"
	@echo "Starter vault copied to $(VAULT_DEST)"
	@echo "Next: open that folder as a vault in Obsidian, then start Claude Code or Cowork in it."

install:
	@mkdir -p "$(SKILLS_DIR)"
	@for skill in $(SKILLS); do \
		echo "  → $$skill"; \
		rm -rf "$(SKILLS_DIR)/$$skill"; \
		cp -R "plugin/skills/$$skill" "$(SKILLS_DIR)/"; \
	done
	@echo "Installed $(words $(SKILLS)) skills into $(SKILLS_DIR). Restart Claude Code to pick them up."
	@echo "If you also installed the writers-pkm plugin, remove one of the two so the skills aren't loaded twice."

package: clean
	@mkdir -p $(DIST)
	@cd plugin/skills && for skill in $(SKILLS); do \
		echo "  → $$skill.skill"; \
		zip -qr "../../$(DIST)/$$skill.skill" "$$skill" -x '*.DS_Store'; \
	done
	@echo "  → writers-pkm-plugin.zip"
	@cd plugin && zip -qr "../$(DIST)/writers-pkm-plugin.zip" . -x '*.DS_Store'
	@echo "  → writers-vault.zip"
	@tmp=$$(mktemp -d) && cp -R starter-vault "$$tmp/writers-vault" && \
		(cd "$$tmp" && zip -qr "$(CURDIR)/$(DIST)/writers-vault.zip" writers-vault -x '*.DS_Store') && \
		rm -rf "$$tmp"
	@echo "Built $(DIST)/"

clean:
	@rm -rf $(DIST)

check:
	@python3 scripts/check.py
