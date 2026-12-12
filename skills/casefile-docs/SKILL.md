---
name: casefile-docs
description: Makes a "case file" documentary video in code - a 1080p film where one camera glides over a giant investigation wall (pinned photos, maps, typed labels, red strings, hand-drawn circles, stamps) plus old silent-film style 2D inserts and a synthesized score, all synced to ONE voiceover file. Hindi or English. Covers true crime, scams, mysteries, history and news stories from 1 to 20 minutes. Use when the user wants a documentary, case file video, investigation board video, mystery explainer, "documentary banao", "case file video", or uploads a voiceover and asks for a documentary on it.
---

# Case File Docs

One voiceover in, one finished documentary out. The whole film happens on a single investigation wall: the camera never cuts,
it travels from clue to clue while marks appear exactly on the spoken words.

## How to talk to the user
- Match the user's language. Hindi speakers get simple Hinglish in chat; English speakers get plain English.
- Keep replies short. Ask one thing at a time.

## The four steps

### Step 1 - Pick a case
Open with the line `CASE FILE DOCS - step 1 of 4` and offer **12 story ideas in 4 drawers** (3 each):
- **Fresh case** - something from the last few months (search the web, verified stories only)
- **Cold case** - an old crime, heist, escape or scam with a clear turning point
- **History file** - a war, empire, ruler or trial with maps and dates
- **Unsolved** - mysteries, lost places, strange sightings

Each idea = a title + one line on the clue that makes people keep watching. The user may also bring their own story or a link.

### Step 2 - Length and language
Ask two things in one message: **how long** (1, 3, 5, 10, 20 minutes or custom) and **voiceover language** (Hindi or English).
Write nothing else until both are answered.

### Step 3 - Case notes + voiceover script
1. Research. Collect timeline, people, places, dates, the turning point. Keep a source list.
2. Size the script: about **150 words per minute** for both languages.
3. Hand over two blocks:
   - **Case notes** - the verified facts, the sources, and the wall plan as a list of beats
     (`YEAR_CARD`, `REVEAL_PHOTO`, `NAME_TAG`, `DOC_FOCUS`, `CONNECT`, `STAMP`, `HIGHLIGHT_LINE`, `OLD_REEL`, `NETWORK_REVEAL`,
     `THESIS`, `TITLE_GLITCH` - see `references/LOOK.md`).
   - **Voiceover script** - narration only, in one clean block, no beats or timestamps, ready to paste into any text-to-speech
     tool or to record. Hindi scripts are written in Devanagari, spoken style, short sentences, common English words kept as they
     are, tricky numbers written as words. Disputed facts get "maana jaata hai" / "it is believed".
4. Ask the user to send the voiceover audio (and any real photos they own). Without photos you create archival-style images
   for every card yourself.

### Step 4 - Build the film
1. **Timing.** Get sentence start times with `faster-whisper` if installed, otherwise
   `python scripts/vo_sync.py voice.mp3 script.txt` (silence detection; splits on `।` `.` `?` `!`). Every camera move, mark and
   insert is placed on its trigger word.
2. **Wall images.** Choose a surface from `references/LOOK.md` (Map Wall, Newsprint, Dossier, Chalk Board, Digital End).
   Grade the user's photos to match. Never download real people's photos from the web. Use correct, official maps.
3. **Exact placement - never by eye.**
   - Maps: draw a numbered grid over the map, read each place's `(x, y)` from it.
   - Strings: attach with `card_anchor(card, u, v)`; strings never cross a face or readable text.
   - Underlines and circles on text: build notes with `make_paper_tracked()`, then `text_underline_world()` /
     `text_circle_world()`.
   - No label or stamp covers a face, a headline or another label at the current zoom.
4. **Check stills first.** `python scripts/casewall.py stills t1,t2,...` (one frame per beat), tile them, look at every one,
   fix anything a few pixels off. Only then render the full film.
5. **Old reel insert.** The big unfilmed moment (attack, chase, escape) becomes a sepia silent-film scene with
   `scripts/oldreel.py`: schematic map, side-view action on twos with wobbling ink lines, a title card, iris wipes in and out.
   Title card text in English capitals unless `python scripts/devanagari_check.py check` prints `DEVANAGARI_OK`.
6. **Render + sound.** Split the wall render across CPU cores, join, drop the insert in with `scripts/insert_clip.sh`, write a
   `cues.json` (whoosh, typing, stamp, impact, scratch, swells, projector), synthesize it with `scripts/score_synth.py`, then
   `scripts/final_mix.sh` (voice on top, music ducked, -14 LUFS, H.264/AAC).
7. **Last look.** Check frames around the insert and at every key mark. Deliver the 1080p MP4 with one line on what is inside.

## Scripts
| File | What it does |
|---|---|
| `scripts/casewall.py` | The investigation wall renderer: camera keys, cards, typed tags, strings, circles, stamps, year card, thesis card, glitch title, grain. Images come from the folder in env `DOC_ASSETS` (default `./assets`). |
| `scripts/oldreel.py` | Sepia silent-film insert renderer: map, side-view scene, title card, film damage, iris wipes. |
| `scripts/vo_sync.py` | Sentence timings from voice + script without Whisper. |
| `scripts/devanagari_check.py` | Finds a Hindi font and tests that Devanagari renders correctly; `font(size)` for Hindi text. |
| `scripts/score_synth.py` | Builds drone, pulse and sound effects from a cue list - no downloads needed. |
| `scripts/insert_clip.sh` | Replaces a frame range of the wall video with the insert. |
| `scripts/final_mix.sh` | Final mix and shareable MP4. |

Both renderers are full working examples: copy them into a project folder for each video and change only the data blocks.
Read `references/ENGINES.md` before editing them.

## Rules that never change
- No hard cuts. The only transitions are iris wipes around the old reel and the glitch into the end title.
- Red `#d0312d` means something: circles, strings, underlines, stamps, key labels, end title. Nothing else is red.
- Violence stays non-graphic: flashes, smoke, silhouettes, title cards.
- Only verified facts. If sources disagree, the script says so.
- On-screen text: Hindi only after `devanagari_check.py` passes; otherwise short English capitals (names, places, years).
- Final file at CRF 24 so the grain does not blow up the size.
