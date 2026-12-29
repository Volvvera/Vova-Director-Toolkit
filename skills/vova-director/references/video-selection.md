# Video selection

For the official LibTV MCP route, use search_models and get_model instead of CLI commands and the Python CLI preflight below. Confirm equivalent live input constraints and all approval gates. Do not require a local CLI when MCP is connected.

Use libtv model search --type video without keywords, then libtv model <key> for each relevant entry. Mark cached or incomplete results. Show the complete catalog only when requested. Otherwise surface pending choices and material differences. Do not repeat confirmed selections.

Inspect mode-specific settings, advanced settings, properties, rules, input counts and resolution enums. Check duration limits and increments, reference time charges, audio defaults, aspect ratio and likeness restrictions. A public listing does not establish account access.

Use Seedance 2.6 Flash (star-video2.6-flash) or HappyWan-Prime (happywan-prime). Explicitly choose 480p for a demo. After approval confirm the exact HD tier, mode, duration and cost. Use actual enum values, not text in a prompt. Never switch tiers silently.

Run a read-only preflight from the director directory:
`python scripts/check_video.py star-video2.6-flash singleImage2video sample 480 5`

Arguments: key, mode, sample or final, pixel tier, seconds. This checks base fields only. Verify account access, linked restrictions, costs and node configuration manually.

Plan source length separately from final duration. Subtract archive, live footage and stills first. Group continuous action; do not merge unrelated shots to fill a quota. Example: 15 + 15 + 12 seconds minus two one-second overlaps gives 40 edited seconds and 42 generated seconds. Use supported durations only.

Before spending confirm approved versions, key, purpose, mode, dimensions, duration, count, net length, cost cap and scope. Stop for mismatched settings, missing permissions, uncertain charges without trial authorization, or unavoidable unapproved audio. Verify downloaded files before any retry.
