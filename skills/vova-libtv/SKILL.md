---
name: vova-libtv
description: Check LibTV readiness, guide optional installation on Windows or macOS, and connect approved Vova shots to LibTV or prepare a manual handoff.
---

# Vova LibTV Connector

This is an independent Vova skill, not the vendor CLI or the official libtv-cli skill.

## Check first

1. Run the bundled scripts/check.py with Python 3.9+ from this skill's folder. It checks local availability only. Do not inspect credentials, launch login, upload, spend credits or test generation during setup.
2. If setup is requested, use the extracted Vova release folder containing setup.py. Run `py setup.py --libtv` on Windows or `python3 setup.py --libtv` on macOS for a local check. Only with explicit installation consent append `--install` to retrieve missing vendor components. Preserve existing tools. Restart Codex after installation.
3. If the release folder is missing, ask for the [Vova release](https://github.com/Volvvera/Vova-Director-Toolkit/releases/latest). Do not guess a download mirror. The vendor release channel is https://api2.liblib.art/api/www/landing-activities/getById?id=240. If a download or integrity check fails, stop and offer manual handoff.
4. For connection checks use the verified executable's --version, then account info only when requested. Report login status only. If needed, let the user run login web privately. Never request login codes or print account records.

## Production

Use ../vova-director/references/libtv.md and the installed vendor skill. Verify actual model support, rights, approved frame, scope, duration, sound, credit limit and pending jobs. A successful check is not permission to run. Use ../vova-director/references/video-selection.md for video. One operator submits each job. Never retry unknown jobs.

If offline or asked to stop, do not submit new jobs. Follow ../vova-director/references/handoff.md. Return only readiness, the next action and known blockers.
