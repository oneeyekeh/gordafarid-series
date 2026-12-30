# Gordafarid گردآفرید

A 30-episode vertical video series in Persian. A modern retelling of Gordafarid from the *Shahnameh*: she has 30 days to save her building, and 30 episodes to change the ending of a thousand-year-old book.

Three roommates tell the story to a phone in their kitchen. Every few lines, the picture jumps into silly anime. Each episode is a complete joke of 25 to 45 seconds.

This repo holds everything needed to make the next episode: the story, the rules we learned, the scripts, the edit plans and the checks. The videos live elsewhere, see [media](media/README.md).

## Start here

1. [Make an episode](guides/make-an-episode.md): the whole job, step by step.
2. [Story and characters](guides/story.md)
3. [Persian](guides/persian.md): how it should sound, and the pronunciation check.
4. [Comedy rhythm](guides/rhythm.md): the formula and what we measured.
5. [Open loops](guides/loops.md): why people stay to the end.
6. [Picture](guides/picture.md): faces, anime, camera, light.
7. [Prompting the video model](guides/prompting.md)
8. [Finding the next 10x](guides/ten-x.md): what the best episode did, and the [numbers](series/metrics.md) for each one.
9. [Make a trailer](guides/trailer.md): short wordless films that advertise the series.

## What is where

| Folder | What it holds |
|---|---|
| `guides/` | The rules. If two notes ever disagree, the guide wins. |
| `series/` | [All 30 episodes](series/30-episodes.md) and [the numbers](series/metrics.md) |
| `episodes/` | Script, prompts, edit plan and feedback for each finished episode |
| `trailers/` | Trailers: story, prompts and edit plan |
| `tools/` | The editor and the checks |
| `page/` | The timeline page |
| `media/` | A list of the videos and pictures, not the files |

## Episodes

| # | Episode | Status |
|---|---|---|
| 1 | [Thirty days](episodes/ep1.md) | Approved. The model for all the others. |
| 2 | [The tea](episodes/ep2.md) | Approved |
| 3 | [The pot](episodes/ep3.md) | Version 9, waiting for a verdict |
| 4 | [The photo](episodes/ep4.md) | Posted, version A. **10x: 93,508 views in 11 hours** |
| Break | [Four phone selfies](episodes/break1.md) | Posted as trials, waiting for numbers |
| Break 2 | [Drawing episode 5](episodes/break2.md) | Approved |
| 5 to 30 | [Planned](series/30-episodes.md) | |

## Trailers

| # | Trailer | Status |
|---|---|---|
| 1 | [The whole series in 40 seconds](trailers/trailer1.md) | Approved |

## Setup

Made on a Mac. You need `ffmpeg`, Python 3 with `numpy`, and `whisper-cli` with the `large-v3` model.

- `WHISPER_MODEL`: path to `ggml-large-v3.bin`
- `CHROME`: path to a headless Chrome, used to draw the captions
- `fonts/Vazirmatn.ttf`: the caption font, free from [rastikerdar/vazirmatn](https://github.com/rastikerdar/vazirmatn)
- `takes/`: the recordings, listed in [media](media/README.md)

```bash
python3 tools/cut.py ep3     # makes out/ep3.mp4
bash tools/check.sh ep3      # every check, about a minute
```

## License

**Ask me first.** All rights reserved: you can read this repo, but you need my permission to copy, change or use anything in it. See [LICENSE.md](LICENSE.md).
