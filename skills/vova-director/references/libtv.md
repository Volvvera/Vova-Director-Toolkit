# LibTV execution on Windows and macOS

Start with the bundled [Vova LibTV Connector](../../vova-libtv/SKILL.md). Prefer the official Codex MCP plugin when connected. Use its live model and task tools, not the CLI steps below. A missing CLI does not block MCP. Never submit the same job through both routes.

## Optional CLI route only

Read the installed sibling libtv-cli/SKILL.md and relevant node and command guides. With explicit consent, run setup.py --install --libtv from the extracted toolkit using Python 3.9+ to fetch the missing tools from the vendor. Otherwise offer [manual handoff](handoff.md). Use current CLI help and account schema. Never improvise endpoints or reuse unknown credentials.

On macOS use `tv="$HOME/.libtv/libtv"` then `"$tv" --version` and `"$tv" account info`. For the PowerShell examples below use `"$tv"` in place of `& $tv`, quote variable values and pass settings as separate arguments. Never run PowerShell syntax in zsh.

## Read-only checks
```powershell
$tv = "$HOME/.libtv/libtv.exe"
if (!(Test-Path -LiteralPath $tv)) { $tv = (Get-Command libtv -ErrorAction Stop).Source }
& $tv --version
& $tv account info
```

Report login status only. Stop on 401. Let the user sign in; never request tokens. Confirm the workspace and canvas using list help. Pass the exact canvas UUID via -p each time. Never bind the knowledge base root or create canvases without permission.

```powershell
& $tv node list -p $canvas
& $tv model search --type image
& $tv model search --type video
& $tv model $modelName
```

## Authorized steps only
Run individual steps, not a batch. Resolve variables from confirmed values. Build $opts as separate argument pairs using the live schema. Never evaluate user text as shell code. Verify rights, input order, budget and unique version names. Do not overwrite earlier nodes.

1. Create an unrun image node for one standalone image or page, with count=1:
   `& $tv node create $key -p $canvas -t image -s "model=$modelName" --prompt $prompt @opts`
2. After approvals, upload or bind the individual approved crop or standalone file. For a verified single-image mode only:
   `& $tv node create $clip -p $canvas -t video --left $approvedImageId -s "model=$modelName" --prompt $motion @opts`
3. Check exit status after each action. Verify node, inputs, mode, audio, resolution, duration and count with `& $tv node $id -p $canvas`. Only run with authorization: `& $tv node $id -p $canvas --run`. On timeout inspect the original job; never resubmit blindly.
4. Download successful results with `& $tv download -n $id -p $canvas -o $versionDir`. Record shot, version, node, model, cost and local path. Inspect actual media before reporting success.
