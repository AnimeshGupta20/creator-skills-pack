# Creator Skills Pack

Free, open-source **Claude Code skills** that turn one voiceover into a finished video - made fully in code, no paid tools.

> Hindi: Ek voiceover do, poori video code se ban ke milegi. Sab free, sab open-source.

| Skill | What you get |
|---|---|
| [casefile-docs](skills/casefile-docs/SKILL.md) | 1080p "case file" documentary: one camera over an investigation wall (photos, maps, red strings, stamps) + silent-film style inserts + synthesized score. Hindi or English, 1-20 min. |
| [pawn-map-history](skills/pawn-map-history/SKILL.md) | 9:16 history Short: pawn characters acting on a 3D relief map, camera moves, captions, sound effects. Any country, Hindi or English. |

## Install (Claude Code)

```bash
git clone https://github.com/AnimeshGupta20/creator-skills-pack.git
```

Copy the folders inside `skills/` into your Claude Code skills folder:

- Windows: `C:\Users\<you>\.claude\skills\`
- macOS / Linux: `~/.claude/skills/`

Then open Claude Code and say, for example, *"case file documentary banao"* or *"make a history short about the Alaska Purchase"*.

The same folders also work as uploadable skills in apps that accept a `SKILL.md` folder or zip.

## What you need
- Python 3.10+ with `numpy`, `opencv-python`, `pillow`, `scipy`
- `ffmpeg` on your PATH
- Optional: `faster-whisper` for word-exact timing

```bash
pip install numpy opencv-python pillow scipy
```

## Contribute
New skills, fixes, better looks, translations and example videos are welcome - see [CONTRIBUTING.md](CONTRIBUTING.md).
Look for issues labelled **good first issue** to start.

## License
[MIT](LICENSE) - use it, change it, ship videos with it.
