---
name: pawn-map-history
description: Makes a vertical 9:16 history Short in code - little pawn-shaped characters acting on a 3D relief map, with moving ships and armies, camera moves, year cards, short callouts, captions and sound effects, cut to the user's voiceover. Any country, Hindi or English. Gives story ideas, a timed script, a fact table with sources, a storyboard, then the finished MP4. Use when the user wants a history short, map animation, "history short banao", "map wali video", or sends a history topic or voiceover for a short.
---

# Pawn Map History

Vertical history Shorts (`720x1280`, `30 fps`, 45-90 s) where small pawn characters act out the story on a shaded relief map.

## First ask (one message)
- **Which history?** India, USA, world - or a topic they already have.
- **Language?** Hindi (Hinglish chat, Devanagari or Roman voiceover - ask which) or English.
Then keep these choices for the whole chat.

## Quick words the user can type
| User types | You do |
|---|---|
| "ideas" | Step 1 |
| a topic, e.g. "Battle of Plassey 1757" | Step 2 for it |
| "fix: ..." | correct script + fact table, show only what changed |
| "only script" | the voiceover text alone, one copy block |
| audio file + "render" | Steps 3-5 |
| "next: <topic>" | Step 2 again, same look |

## Step 1 - Ideas
8 ideas. For each: title, the opening twist line (under 15 words, the strangest true detail), and what moves on the map.
A good topic has a name people know, an exact year and one detail that sounds impossible.

## Step 2 - Script, fact table, storyboard
1. **Script (45-90 s, ~150-250 words):** open on the twist (6-10 s), jump back to the start ("Ruko, shuru se dekhte hain." /
   "Let's go back."), tell it in short spoken sentences, end on a line that connects back to the opening.
2. **Fact table - always:** every name, number, date and place | value | source | sure / disputed. Legends are marked and the
   script says "kehte hain" / "the story goes". Never invent a number.
3. **Storyboard (10-14 scenes, something new every 4-6 s):** time, line, scene type (MAP or GROUND), who does what, props,
   labels, camera move, one sound.
4. Ask the user to check the facts and send the voiceover. Do not render before the audio arrives.

## Look
Default = **Relief mode**: read `references/LOOK.md` (colours, MAP vs GROUND scenes, pawn character design) and
`references/IMAGE_PROMPTS.md`. About 85 % MAP scenes (top-down relief map), 15 % GROUND scenes (low camera, photo background).
**Layered mode** only when asked ("layered", "physical style"): read `references/LAYERED_MODE.md` - empty map plates, green-screen
sprites, real props instead of route lines.

Pawn character, same in every scene: pawn-shaped body, big round head (1:2), dot eyes, no nose, line mouth, stick arms with
white gloves. No text drawn into images.

## Step 3 - Images
Make every 9:16 keyframe from the prompt templates (Layered mode: clean plates + green-screen sprites).

## Step 4 - Animate + sound
- `scripts/map_animator.py`: cut sprites out and fill the map behind them, `paste_moving_sprite` (spring pop + travel),
  `draw_overhead_message` (2-4 word callouts), `apply_25d_camera` (zoom, pan, tilt, shake, whip blur).
- `scripts/foley_kit.py`: one-shot sound effects per action. Voice 96 %, effects 72 %, no looping music bed.
- Timeline format: `examples/timeline_example.json`.
- Measure the voiceover with ffprobe and cut every scene on its real time. Captions 2-4 words, shrink to fit.

## Step 5 - Deliver
`ffmpeg ... -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest`.
First look at 5-7 frames (edges around sprites, arms over faces, cut-off labels, caption margins). Deliver the MP4 + a short
scene / sound list.

## Watch out
- Characters, ships and props move on their own layers with the map filled in behind - never just zoom a still.
- Glows: draw on a transparent patch, then `alpha_composite` (plain paste wipes alpha).
- ffmpeg pipe: `stdin.close()`, read stderr, then `wait()`.
- Short captions inside the frame, callouts under 4 words, no lip-sync, no long speech bubbles.
- One wrong date and viewers stop trusting the channel - the fact table is never skipped.
