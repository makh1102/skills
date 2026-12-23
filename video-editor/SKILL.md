---
name: video-editor
description: Turn a raw screen recording into a short, shareable walkthrough with filler cut, the narration rewritten and re-voiced by a local AI voice (Heart), and, if the user wants them, boxes, circles and arrows on whatever is being talked about. Use whenever the user asks to edit, clean up, tighten, shorten or polish a video, screen recording, demo or Loom-style walkthrough, to replace or redo their voice or make it more fluent, or to add highlights or arrows to a video, even if they only ask for one of those.
---

# Video editor

People record one take, ramble, and dislike hearing themselves. They want something colleagues will enjoy watching.

For a bare "edit this video", do the whole pipeline and deliver one final file. If they ask for one step only, do that step. Don't stop to ask which edits they want, with one exception: **ask whether to add drawings** (boxes, circles, arrows). Ask with AskUserQuestion at the very start, before the long processing, so it doesn't hold them up later. Skip the question only if the request already says yes or no.

| Default | Value |
|---|---|
| Voice | `af_heart` (the user picked it over `am_michael` and `bm_george`) |
| Cuts | aggressive: filler and also anything unnecessary |
| Highlights | ask every time; if yes: boxes, circles, arrows, no text labels unless asked |
| Output | `<original folder>/<original name> (final).mp4`; never overwrite or touch the original |

Everything runs on the machine. The recording often shows internal work, so don't upload audio, frames or transcript to an outside service without permission.

## Setup

```bash
S=<this skill's folder>/scripts
bash $S/setup.sh                      # once; cached in ~/.cache/polish-screen-recording (~400 MB)
PY=~/.cache/polish-screen-recording/venv/bin/python
```

Work in the scratchpad. macOS screen recording names contain a narrow no-break space before AM/PM, so pass paths through a shell glob (`~/Downloads/Screen\ Recording*1.29.26*.mov`), not typed out. A screenshot of a file list usually means "find this in Downloads or Desktop".

## 1. Understand it

```bash
$PY $S/transcribe.py video.mov          # word<start,end>
$PY $S/frames.py video.mov sheets 2     # timestamped contact sheets, one frame per 2 s
```

Read the sheets. Check the transcript matches this video; an earlier one in the chat may be of a different recording.

## 2. Cut

Write `cuts.json`, a list of `[start, end]` seconds to remove, using word timestamps:

- ums, repeats, false starts, long pauses
- greetings' padding, asides, apologies, "I'll put a TLDR", points already made
- the tail where they reach for the stop button

```bash
$PY $S/cut.py video.mov cuts.json cut.mp4 && $PY $S/transcribe.py cut.mp4
```

Read the new transcript for broken sentences. Tell the user about anything cut that carried meaning, especially credit to a colleague, so they can restore it.

## 3. Re-voice

Write `script.json`: `[{"at": 0, "text": "..."}, ...]`, one entry per sentence or two, `at` being the second in `cut.mp4` where that topic starts on screen (from its word timings). The first `at` is 0.

Rewrite so it sounds fluent and spoken, keeping their points and first-person voice. Don't invent claims or opinions. Use "their" for people whose pronouns weren't stated. Cut anything that still adds nothing.

```bash
$PY $S/narrate.py cut.mp4 script.json voiced.mp4 af_heart
```

The video is stretched or trimmed per entry to fit the narration, so timings change: transcribe and sheet `voiced.mp4` again before step 4. If they want to compare voices, `narrate.py --sample <voice> "text" out.wav`.

## 4. Highlight

Only if they said yes. Otherwise save `voiced.mp4` as the final output and skip this step.

Write `shapes.json`. Coordinates are in a space **640 wide** (height follows the aspect ratio), the same as one tile on the sheets. Times are seconds in `voiced.mp4`.

```json
[{"start": 1.6, "end": 4.5, "shapes": [["box", 122, 104, 214, 130], ["arrow", 250, 90, 216, 112]]},
 {"start": 48, "end": 50, "shapes": [["oval", 424, 162, 603, 290]]}]
```

`box`/`oval` take two corners; `arrow` takes tail then tip.

- Show a shape while the thing is being said, for 2 to 6 seconds, one idea at a time.
- Skip moments with nothing to point at, such as the closing remarks. Clutter is worse than none.
- Before placing shapes around a page change or scroll, run `frames.py voiced.mp4 dense 1 <from> <to>`, so a box doesn't linger over a different screen.

```bash
$PY $S/highlight.py voiced.mp4 shapes.json "<original name> (final).mp4" checks
```

Look at `checks/start.png` and `checks/end.png` (each highlight just after it appears and just before it goes). Fix misplaced ones and re-render.

## Hand over

Embed the video, give old and new length, and list briefly what was removed or reworded. Say the voice is AI. Say what you did not verify: stills and transcripts aren't the same as watching it, so ask them to play it once.
