# PRD: ccfg-xcfg (Claude/Codex Profile Switcher)

## Summary
`ccfg-xcfg` is a Linux-only Python CLI package that provides two commands—`ccfg` for Claude and `xcfg` for Codex—to list, inspect, create, and switch configuration profiles via symlinks. It targets users who maintain multiple provider profiles and want a fast, safe, colorful CLI workflow.

## Goals
- Provide a simple CLI to switch active profiles using symlinks.
- Support profile discovery, inspection (masked secrets), and cloning.
- Offer consistent UX with bright colors and emoji markers.
- Work with fixed default locations but allow overrides by flags.
- Installable with `pipx`.

## Non-Goals
- Windows/macOS support.
- Editing or validating credentials beyond existence.
- Network operations or provider API calls.
- Automatically downloading or syncing configs.

## Users & Use Cases
- Power users running multiple Claude/Codex providers or environments.
- Quickly swap active profile for testing or cost control.
- Inspect configured endpoints/models without exposing secrets.
- Clone active profile into a new profile for customization.

## Scope
Two commands in a single Python package:
- `ccfg` operates on `~/.claude` by default, managing `settings.json.*`.
- `xcfg` operates on `~/.codex` by default, managing `auth.json.*` and `config.toml.*` as a pair.

## Functional Requirements

### Common
- Always emit bright ANSI colors and emoji markers; no auto-disable.
- Support `--claude-dir` and `--codex-dir` to override base directories.
- Exit codes: `0` on success, `1` on error.
- No network access or external system dependencies.

### Commands
Each CLI supports:
- `list`: show all profiles, mark active, and show symlink target.
- `current`: show active profile name and target path.
- `use <name>`: switch active profile to the selected name.
- `inspect <name>`: show masked key fields from profile.
- `create <name>`: copy current active profile to new `.<name>` files.

### Claude (`ccfg`)
- Profiles are files named `settings.json.<name>`.
- Active config is symlink `settings.json` → `settings.json.<name>`.
- `inspect` outputs all `env` keys, with secrets masked.

### Codex (`xcfg`)
- Profiles are paired files: `auth.json.<name>` and `config.toml.<name>`.
- Active configs are symlinks `auth.json` and `config.toml`.
- `use` requires both files exist; otherwise error and do not switch.
- `inspect` reads both files and shows masked key fields.

### Symlink & File Safety
- `use` overwrites existing symlinks automatically.
- If the active file exists and is not a symlink, rename to `*.bak` before linking.
- `create` copies from the current active profile; errors if no active profile.

### Masking Rules
- All secrets are masked; no option to show full values.
- Masking preserves a short prefix and hides the rest (e.g., `sk-ant-****`).

## UX Requirements
- Bright color palette with emoji markers:
  - Active: `✅`
  - Available: `📄`
  - Missing pair (xcfg list): `⚠️`
- Examples:
  - `✅ foxcode -> /home/user/.claude/settings.json.foxcode`
  - `⚠️ privnode (missing config.toml.privnode)`

## CLI Examples
```
ccfg list
ccfg current
ccfg use foxcode
ccfg inspect packycode
ccfg create newprofile

xcfg list
xcfg use privnode
xcfg inspect packy
```

## Packaging & Installation
- Single package name: `ccfg-xcfg`.
- Provide console entry points `ccfg` and `xcfg`.
- Install with `pipx install .` for local development or `pipx install ccfg-xcfg` if published.

## Success Criteria
- Switching profiles updates symlinks correctly and safely.
- `xcfg` refuses to switch when profile pairs are incomplete.
- `inspect` never reveals full secrets.
- `list`/`current` clearly indicate the active profile.
- Works on a default Linux system with Python 3.10+.

## Open Questions (for implementation)
- Whether to timestamp `.bak` files on collision.
- Precise list of fields to display in `xcfg inspect` (auth/config keys).
