---
name: vova-libtv
description: Check LibTV readiness, guide optional installation on Windows or macOS, and connect approved Vova shots to LibTV or prepare a manual handoff.
---

# Vova LibTV Connector

This is an independent Vova skill, not the vendor CLI or the official libtv-cli skill.

## Official Codex MCP plugin (preferred on Windows and Mac)

Check the active session for LibTV MCP tools and connection status first. A missing CLI never means MCP is missing. Use a read-only connection check when available. Do not generate test media. If connected, use the official libtv-use skill and live MCP schemas under Vova approval gates. Skip CLI installation and CLI-only validation.

For an explicit plugin install request, follow [LibTV Marketplace](https://github.com/liblib-ai/marketplace). Check installed plugins and marketplaces first. Run only missing steps with the Codex CLI and Git available:

```sh
codex plugin marketplace add https://github.com/liblib-ai/marketplace.git --ref main
codex plugin add libtv@libtv
```

Reload plugins or start a new Codex task. Ask the user to complete OAuth for libtv in MCP connection management. The production endpoint is https://mcp.liblib.tv/mcp. Do not duplicate server entries, remove legacy configurations without consent, request codes or claim a verified connection before checking. If tools are unavailable, distinguish unavailable, installed and awaiting login. Offer manual handoff or optional CLI setup.

## Optional CLI only

1. Run the bundled scripts/check.py with Python 3.9+ from this skill's folder. It checks local availability only. Do not inspect credentials, launch login, upload, spend credits or test generation during setup.
2. If setup is requested, use the extracted Vova release folder containing setup.py. Run `py setup.py --libtv` on Windows or `python3 setup.py --libtv` on macOS for a local check. Only with explicit installation consent append `--install` to retrieve missing vendor components. Preserve existing tools. Restart Codex after installation.
3. If the release folder is missing, ask for the [Vova release](https://github.com/Volvvera/Vova-Director-Toolkit/releases/latest). Do not guess a download mirror. The vendor release channel is https://api2.liblib.art/api/www/landing-activities/getById?id=240. If a download or integrity check fails, stop and offer manual handoff.
4. For connection checks use the verified executable's --version, then account info only when requested. Report login status only. If needed, let the user run login web privately. Never request login codes or print account records.

## Production

Use the connected MCP tools or the CLI instructions in ../vova-director/references/libtv.md, never both for the same job. Verify actual model support, rights, approved frame, scope, duration, sound, credit limit and pending jobs. A successful check is not permission to run. Use ../vova-director/references/video-selection.md for video. One operator submits each job. Never retry unknown jobs.

If offline or asked to stop, do not submit new jobs. Follow ../vova-director/references/handoff.md. Return only readiness, the next action and known blockers.
