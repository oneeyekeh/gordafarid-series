# Comedy rhythm formula

**Calm start + long runs + instant replies + a climbing voice + one tiny hold + a slow, acted punchline.**

This is about timing only. We never copy anyone's jokes or voice.

1. **Start flat.** Who, where, what is wrong. Low voice, no drama, normal speed.
2. **One storyteller** carries runs of 6 to 10 seconds, linked with بعد، خلاصه، دیدم، که.
3. **Friends jump in** with one to three words, within a fifth of a second. Show the friend's face as they start, then cut to the anime. A second voice over anime confuses people.
4. **Climb.** The voice gets higher and the replies come sooner. Not louder, and the words never speed up.
5. **Hold once,** about a third of a second, right before the surprise. «خلاصه» and a reveal like «ده تا غول…» get a short beat of their own.
6. **Land it slowly.** Slower, higher, acted, with sound words said three times: «یواش، یواش، یواش». One short last line, then out.

**Aim for:** silence under 20%, usual gap about a quarter of a second, no gap over 0.7 seconds.

**Speed comes from not waiting, never from faster words.** Episode 3 version 7 was told to talk fast. It got the rhythm and ruined the pronunciation.

## What we measured

| Example | Silence | Usual gap | Longest run |
|---|---|---|---|
| Mehran Modiri, the scary mask story | 11% | 0.26 s | 10 s |
| Two friends telling a memory on his show | 13% | 0.21 s | 10 s |
| Three friends on the Haagirvaagir podcast | 7 to 12% | 0.19 to 0.26 s | 15 s |
| Abutaleb Hosseini, stand-up | 15 to 23% | 0.23 to 0.43 s | 11 s |
| Our episode 2, approved | 14% | 0.18 s | 10 s |
| Our episode 3, version 6: too choppy | 32% | 0.43 s | 4 s |
| Our episode 3, version 7: words rushed | 14% | 0.26 s | 9 s |
| Our episode 3, version 9 | 19% | 0.23 s | 7 s |
| Our episode 4, version B | 20% | 0.27 s | 5 s |
| Our episode 4, version A | 20% | 0.26 s | 5 s |

How Modiri does it: a quick flat setup, his one long pause (0.9 s) just before he introduces the character, then unbroken runs through the plan, a 0.3 s hold, and a slow, high, acted landing. His pitch climbs about 8 semitones while the loudness stays level.

**A new example:** measure it with `tools/rhythm.py` and `tools/formula.py`, and add a row here and on the page.

## In the edit

- Keep whole stretches of 8 to 10 seconds of one take. Change takes only under anime. Building scenes from short separate lines is what made version 6 choppy.
- Find the true gap first with `tools/fine.py FILE from to` (quieter than -40). An "s" or "z" looks like silence and must not be split.
- Where a wait is cut out on a real face, the next shot is a little closer, so it reads as a new shot.
