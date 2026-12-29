# Team coordination

Choose only the roles needed. No empty chats. Users can intervene in any role conversation.

| Need | Skill | Stop at |
|---|---|---|
| Verify source material | vova-research | Facts, provenance and conflicts |
| Watch or discover references | vova-inspiration | Links, timecodes and ideas |
| Write or revise | vova-writer | Script review |
| Plan shots | vova-storyboard | A review |
| Image, edit or motion prompts | vova-prompts | Clean text |
| Execution or manual takeover | vova-producer | Authorized files or handoff |

## Visible conversations
Check for create_thread and read_thread in this session first. If unavailable, give one ready-to-paste brief for a new chat in the same project: exact role invocation, files, requested result, constraints and stop point. Ask the user to return the path or result. Do not claim the chat exists or that updates synchronize. Missing chat tools do not block independently authorized CLI checks.

Only on an explicit request to create a role chat, use list_projects to match the current directory and create_thread with the local project target. Title it Project | Role | Task. Do not substitute a fork, side chat or hidden agent. Verify the returned threadId, title and project with read_thread and give the user the actual entry point. If creation times out, check list_threads before retrying. If unavailable, say so. Continue the same task in its existing chat.

Provide the skill path, inputs and versions, locked constraints, task, shot IDs, output format, stopping point and authorized budget. Do not assume inherited history. Only the director updates docs/blackboard/state.yaml in the project. Preserve existing keys, recording owner, thread ID, decisions, progress and output paths without credentials.

Use wait_threads and read_thread to check the latest decisions before handoff, delivery or spending. Never assume automatic synchronization. Pause affected work if the user intervenes. Ask about unresolved conflicts only. Sending messages across chats requires explicit user permission.

## Review
Parallelize only independent tasks. Show references before writing when starting from scratch. Use approved inputs between stages. Only one operator submits jobs. On takeover stop new submissions and reconcile pending tasks. Review once, fix minor formatting directly and report costly changes before proceeding. No automatic retries. An independent reviewer is off by default; if requested, watch once, give up to three timecoded suggestions and stop.
