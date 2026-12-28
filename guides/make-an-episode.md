# Make an episode

1. **Write the joke in five lines.** Who, what is wrong, what she tries, the surprise, the last line. One object runs through it (the paper, the tea, the pot). Someone who has seen nothing else must get it.
2. **Write the talk** in everyday Tehran Persian, 65 words at most for 30 seconds ([why](ten-x.md)). Every reply grabs a word from the line before. Follow the [rhythm formula](rhythm.md), and check that every answer opens a new question ([open loops](loops.md)).
3. **Add every new word** with its exact sound to `tools/syl.py`.
4. **Get it approved** before filming.
5. **Film the kitchen.** Two long takes of 16 to 22 seconds, everyone's lines in one prompt, four tries each. See [prompting](prompting.md).
6. **Check every take:** `python3 tools/say.py takes/NAME.mp4:script.txt`. Look at big stills too: faces, the red mark, hands, clothes without letters.
7. **Film the anime.** It acts out what the voice says at that second. See [picture](picture.md).
8. **Write the edit plan** as `episodes/epN.py` (copy `ep4b.py`; the format is explained in `tools/plan.py`). Sharpen the chosen takes with `tools/sharpen.sh`. Keep long stretches of one take. Cut out the waiting, never the words. Show whoever starts talking, then go to anime.
9. **Cut it:**
   ```bash
   python3 tools/cut.py epN          # first cut
   python3 tools/level.py epN        # same loudness for every line
   python3 tools/cut.py epN sound    # sound again, with the new levels
   bash tools/check.sh epN           # all the checks
   ```
10. **Fix what fails with another whole take.** Then show it.
11. **Save what you learned** in the guides and in `episodes/epN.md`.
12. **After posting, write down the numbers** in [series/metrics.md](../series/metrics.md) at 24 hours and 7 days, and compare with [the 10x guide](ten-x.md).

## A cut is ready when

- The pronunciation check says PASS.
- Silence is under 20% and no gap is longer than 0.7 seconds.
- No line says CUT OFF.
- The music sits about 19 dB under the voices.
- You looked at the whole video in small steps: no odd limbs, nothing in her hands before she picks it up.
- The director has listened to it.
