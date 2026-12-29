# Storyboard delivery

Use the project template if supplied. Otherwise return only the following Markdown table, with no preface, footer, totals or review notes. Use editable project files when requested. No project creation for discussion.

| Shot | Duration | Narration | Description | Framing | Camera | Reference | Notes | Transition | Sound |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 2.5 | Twenty years, | Someone raises a hand while the speaker writes. | Medium | Fixed from the back | Venue pending | G1, 4.5s total | Hand stays raised as attention shifts to the speaker. | Pen grows quiet |
| S02 | 2 | [No narration] | The hand softens. The speaker stops writing and looks up. | Medium | Same position, shift focus | Same angle | G1 continued | Hold the response. | Pen stops, room tone continues |

These rows are illustrative. Keep shot IDs stable. Use S02A for inserts. Each row describes a beat, not necessarily a cut. Internally plan the camera path and viewer attention. Show start, action, end, light and handoff. Record real sources, timecodes or pending status. Label generated imagery, archive, live action and scientific illustration accurately.

Split the exact narration in original order. Use [No narration] for silent beats. Keep dialogue and captions separate. Use positive net seconds; deduct overlaps once. Default promotional beats are at most 3 seconds. Note longer takes and reasons. Never evade hard limits by splitting rows.

## Internal validation
From the director folder run:
`python scripts/check_board.py narration.txt board.md --target 60`

Omit --target without a known duration. Use UTF-8 plain narration only. Keep cells single-line without embedded pipes. The first eight headings above are required by name. Compare nonstandard layouts manually. Check timing assumptions, actual read duration, transitions and creative quality separately.
