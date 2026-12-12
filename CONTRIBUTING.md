# Contributing

Thanks for helping! Hindi or English, both are fine in issues and pull requests.

## How to send a change
1. Fork this repo and create a branch.
2. Make your change (one idea per pull request).
3. Test it: run the skill once in Claude Code, or at least run the script you changed.
4. Open a pull request and write what you changed and how you tested it. A screenshot or short clip helps a lot.

## What we are looking for
- **New skills** - a folder in `skills/<name>/` with a `SKILL.md` (front matter `name` + `description`), plus any `scripts/` and
  `references/` it needs. It must work with free tools only.
- **Fixes** - bugs in the scripts, Windows / macOS / Linux problems, missing install steps.
- **New looks** - surfaces for `casefile-docs`, map styles or characters for `pawn-map-history`.
- **Languages** - voiceover and on-screen text support for more Indian and world languages.
- **Examples** - a sample voiceover + the video it produced, in `examples/`.

## Good first issues (ideas)
- Add a `requirements.txt` for each skill.
- Make the `.sh` scripts also work on Windows (PowerShell or Python versions).
- Add a new surface to `casefile-docs/references/LOOK.md` (e.g. a newspaper archive wall).
- Add an India map colour set to `pawn-map-history/references/LOOK.md`.
- Translate a `SKILL.md` intro into another language.

## Rules
- Only code, text and images you made yourself or that are free to share (say the licence).
- No API keys, passwords or personal data in any file.
- Keep it friendly. Be kind in reviews.

By contributing you agree your work is shared under the [MIT License](LICENSE).
