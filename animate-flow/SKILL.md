---
name: animate-flow
description: Show a process, flow or proposed change as an animated diagram that builds itself step by step and plays inline in the chat, with pause and a time slider. Use when the user asks to animate a process, flow, pipeline or idea, asks for an "animated process diagram" or "the same animation as before", or asks for a video to explain how something works. For a static or clickable explanation of existing code use investigate.
---

# Animate flow

A diagram that builds itself step by step and plays inline in the chat. The default deliverable is the inline HTML page, not a video file or a published artifact. Make an MP4 only when the user asks for a file they can send or post.

## Before drawing

1. Get the process right first. Read the code or source it describes. Mark anything proposed or not yet built.
2. Pick one small, made-up example and keep the same items in every scene.
3. Write the scenes as one line each. If a scene needs two ideas, split it.

## Scenes, in order

1. **Today**: how it works now, ending on what goes wrong.
2. **One step per scene**: what goes in, what changes, what comes out.
3. **The whole flow**: every step as a box with arrows, new parts in blue.

Skip "Today" when there is nothing before it. Three to six scenes, about 6-8 seconds each.

Each scene has a short title, one line under it, and at most one takeaway sentence. Use everyday words.

## Build

Copy [template.html](template.html) into the scratchpad and replace the sample scenes and `D`, the length in seconds. Keep the player as it is.

- `head(from, to, title, line)` titles a scene.
- `G(from, to, svg, dx, dy)` shows an element between two times, sliding in from `dx, dy`.
- `B` box, `A` arrow, `T` text. Classes: `info` new or in focus, `ok` good, `warn` problem.
- Colors come from the theme variables, so it works in light and dark. Never rely on color alone: label it.
- The stage is 760 x 430. Keep text inside its box.

## Check and show

1. Check each scene, not only the first frame: preview a throwaway copy with `t` set near the end of each scene, one iframe per time. Fix overlaps, clipped text and arrows that imply the wrong order.
2. Show it with `html_render` (check with `html_preview` first). Without those tools, save the file and give its absolute path.
3. In the reply, say only what the animation does not: whether it is built or a proposal, and what it leaves out.

## When a video file is asked for

Recording needs a browser tab: serve the file's folder on 127.0.0.1, open it, start the recording, call `restart()`, wait `D` seconds, stop. Then close the tab and stop the server. Say if you have not watched the result.
