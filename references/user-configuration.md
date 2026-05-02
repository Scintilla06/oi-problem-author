# User Configuration Reference

This repository ships generic public defaults. Before using the skill for real packages, load any user-local configuration and treat it as higher priority than the built-in defaults.

## Lookup Order

Look for a YAML config in this order:

1. `OPA_STYLE_CONFIG`, if the environment variable is set.
2. `.oi-problem-author.yaml` in the current project or package workspace.
3. `~/.config/oi-problem-author/style.yaml`.
4. If no config exists, use the generic defaults in `references/` and mention that no personal style config was found.

Never require users to commit this local config to the public skill repository.

## Recommended Setup

Users can start from:

```bash
mkdir -p ~/.config/oi-problem-author
cp config/style.example.yaml ~/.config/oi-problem-author/style.yaml
```

They should then edit their local copy and fill in their own code style, editorial style, output root, sample policy, and validation preferences.

## Privacy Rules

The public repository should not contain private local paths, cloud-drive names, personal archive file names, tokens, or institution-specific notes. If such details are useful, keep them in the local YAML config or provide them only inside the private agent session.

When exporting, publishing, or committing the skill, scan for:

- absolute home paths such as `/Users/...` or `/home/...`
- cloud-drive or sync-provider account names
- private repository names or local archive names
- GitHub tokens, API keys, and passwords
- personal school, company, or account identifiers unless intentionally public

## How Agents Should Apply Config

Configuration is an override layer, not a replacement for correctness rules.

- `output.root` controls where fresh packages are created.
- `code_style` controls standard and auxiliary C++ solution style.
- `editorial_style` controls `solution.md` prose and structure.
- `statement_style` controls public statement conventions.
- `scoring` controls score/test-point defaults.
- `validation` controls the minimum validation checklist.

If the local config conflicts with explicit user instructions in the current conversation, follow the current conversation and record the override in `reports/design-brief.md` or `reports/input-lock.md` when relevant.
