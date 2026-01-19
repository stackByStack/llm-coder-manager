# ccfg-xcfg

Two CLI tools for switching Claude and Codex profiles via symlinks, with masked inspection and simple profile cloning.

## Overview
- `ccfg` manages Claude configs in `~/.claude`
- `xcfg` manages Codex configs in `~/.codex`
- Profiles are selected by symlink, so switching is instant and reversible

## Assumptions
You already keep multiple config variants in a naming pattern, and want to switch between them:
- Claude: `settings.json.<profile>` inside `~/.claude`
- Codex: `auth.json.<profile>` and `config.toml.<profile>` inside `~/.codex`

### Example layout (expected patterns)
```
~/.claude/
  settings.json -> settings.json.personal
  settings.json.personal
  settings.json.work

~/.codex/
  auth.json -> auth.json.personal
  config.toml -> config.toml.personal
  auth.json.personal
  config.toml.personal
  auth.json.work
  config.toml.work
```

## Install (local)
```
pipx install .
```

## Usage
Basic commands:
```
ccfg list
ccfg current
ccfg use personal
ccfg inspect personal
ccfg create newprofile

xcfg list
xcfg current
xcfg use personal
xcfg inspect personal
xcfg create newprofile
```

Override base directories if needed:
```
ccfg list --claude-dir /path/to/claude
xcfg list --codex-dir /path/to/codex
```

Output uses bright ANSI colors and emoji markers; examples are shown as plain text for readability.

## Safety notes
- If `settings.json`, `auth.json`, or `config.toml` is a regular file, the CLI backs it up to `*.bak` before creating a symlink.
- `inspect` always masks secrets; there is no full-secret display option.
- `create` copies from the current active profile to a new `.<profile>` file.

## Troubleshooting
- `xcfg use <name>` fails with "missing pair": create both `auth.json.<name>` and `config.toml.<name>`.
- "not a symlink" warnings: your active file is a regular file; switching will back it up once.
- "dir not found": check `~/.claude` or `~/.codex`, or pass an override flag.

## Uninstall
```
pipx uninstall ccfg-xcfg
```
