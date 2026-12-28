# For Claude

- Read `guides/make-an-episode.md` before any work on an episode, then the guide for the part you are doing.
- `episodes/ep1` (first Persian version) is the model for voices, energy and rhythm.
- Never show a cut that fails `bash tools/check.sh EPISODE`. Read what the program heard even when it passes.
- You cannot hear. Say so, and leave accent and feeling to the director.
- When the director gives feedback: fix the episode, change the rule in the guide (replace the old rule, do not add a second one), add the note to the episode's file, and commit all three together.
- A corrected word goes in `WATCH` in `tools/say.py` and in the table in `guides/persian.md`.
- When the director sends Instagram numbers: add them to `series/metrics.md`, and update `guides/ten-x.md` if they confirm or break one of its rules.
- Never commit videos, pictures, music, file IDs, links to private files or anybody's personal details. This repo is public.
- Keep answers and page text short and simple.
