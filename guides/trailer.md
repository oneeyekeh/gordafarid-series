# Make a trailer

A short, wordless anime film that makes people want the series. We make one now and then to advertise it. The model is [trailer 1](../trailers/trailer1.md).

## The shape

1. **Start quiet and close.** One small thing moving: tea shaking, an eye, a hand. One second to a second and a half per picture.
2. **Drop.** The music explodes on the first clash.
3. **One breath of sadness.** Three slow pictures, one lonely instrument.
4. **The biggest part.** Everything at once, faster and faster, down to a quarter of a second per picture.
5. **Stop.** One still picture and the title.

For a **15-second** one: 3 seconds quiet, 9 seconds big, 3 seconds for the title. Use one episode or one question, not the whole story.

## The steps

1. **Music first.** Instrumental, 120 beats a minute, so half a second is one beat. Every picture lasts 0.25, 0.5, 1 or 1.5 seconds.
2. **One key picture per place,** made with the character sheets: GPT Image 2.6.
3. **Film 15 seconds at a time** with Seedance 2.6, five to seven shots in one prompt, "hard cut between every shot". Say "nobody talks, lips closed".
4. **Cut it** with a copy of `trailers/trailer1.py`. Each row is one picture: length, file, in, out, loudness of its sound.
5. **Watch it at eight pictures a second,** not only the first and last frame of each shot. That is where the bugs are.

## Check before showing it

- Every person against the character sheet: earring, nose ring, the red mark on HIS right side, no new scars.
- The same helmet, clothes and size from shot to shot.
- Nothing plays backwards, nothing passes through anything, no stray frame at a cut.
- Never ask for a face reflected in an open helmet. It looks like a head inside.
- "Old Persian book" alone gives a European one. Describe the painting on the page.
- The quiet part is at most 8 dB below the loud part, or phones lose it.
- The title touches nothing.

**To fix a face:** take the exact frame, correct it with the character sheet, then animate that picture for 4 seconds.
