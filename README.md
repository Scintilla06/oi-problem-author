# oi-problem-author

A Hermes Agent skill for generating complete Chinese OI problem packages in a formal NOIP / 联合省选 / NOI style.

This repository is intentionally public and portable. It does not contain any private local paths, personal archives, or user-specific code samples. Users should configure their own output directory, code style, editorial style, and package preferences locally.

## Install

Copy or symlink this directory into your Hermes skills directory, for example:

```bash
mkdir -p ~/.hermes/skills
cp -R oi-problem-author ~/.hermes/skills/oi-problem-author
```

Then start a new Hermes session and load `oi-problem-author`.

## Configure your own style

The skill looks for a local style config in this order:

1. the path set by `OPA_STYLE_CONFIG`
2. `.oi-problem-author.yaml` in the current project or package workspace
3. `~/.config/oi-problem-author/style.yaml`

Start from the template:

```bash
mkdir -p ~/.config/oi-problem-author
cp config/style.example.yaml ~/.config/oi-problem-author/style.yaml
```

Edit that file to describe your own code style, editorial style, output root, sample policy, and validation preferences. Keep private paths and personal notes in your local config, not in this public repository.

You can also set only the output root for the scaffold script:

```bash
export OPA_OUTPUT_ROOT="$HOME/oi-problem-packages"
scripts/init_problem_package.py task-name
```

## Contents

- `SKILL.md`: main workflow for the agent
- `references/`: public defaults and style contracts
- `config/style.example.yaml`: user-local configuration template
- `scripts/init_problem_package.py`: scaffold a package layout
- `scripts/check_package.py`: validate a package layout and required artifacts

## Privacy model

Public repository files should contain only generic defaults. Do not commit:

- local absolute paths
- personal cloud-drive names
- private code archive file names
- account tokens or credentials
- institution- or identity-specific notes that are not intended to be public

Put those in your local config or provide them in the current private agent session instead.
