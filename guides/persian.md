# How the Persian should sound

Everyday Tehran speech, relaxed, words running into each other. Never read out word by word. Real spoken forms: خونه‌مو، کلاهمو، منم، درو, never the bookish «خونه‌ی من رو».

## Words that came out wrong before

| Word | Say | Not |
|---|---|---|
| سهراب | Soh-raab | Sah-raab |
| غول | ghool, like "cool" | ghol |
| دزدی | dozdi | duzdi |
| بیا تو، رفتم تو | too (inside) | toh (you) |
| کو؟ | koo. Safer: «کجاست؟» | ko |
| و در رو بستم | va dar ro bastam, last "-tam" clear | o daro baastam |
| نصفه‌شب | nesfe shab | nesf shab |
| کلاهِ مامانمو | kolaah-e maamaanamo, one soft "e" | kolaahe-ye |
| کلاه رو | kolaah, tiny breath, ro | kolaaho |
| قابلمه | ghaab-la-me, the b touches the l | ghaabelame |
| قابلمه‌مو | ghaab-la-ma-mo | |
| خُرُپُف | khoro-pof, one word, three short o's | khoro ... puf |
| مزاحم بشم | mozaahem besham | mazaahim basham |
| نمی‌دم | nemidam | namidam |
| برد، بردم | bord, bordam | bard |
| فکر کردم | fekr kardam | feker |
| هدیه‌ست | hedyast | |
| پاکتو این | paketo in. Never «پاکتا رو این», the "ro" turns into "raa" | paketaa raa in |

## The pronunciation check

Every take and every finished episode goes through this before anyone hears it. Voices only: the music confuses it.

```bash
python3 tools/say.py takes/NAME.mp4:script.txt                                  # a take
python3 tools/voiceonly.py ep3 && python3 tools/say.py out/vo-ep3.wav:ep3       # a finished cut
```

1. **Speed.** Aim for 5 to 7 syllables a second. Above 7.5 fails.
2. **Words.** Whisper writes down the Persian it hears. At most 5% may differ from the script.
3. **Sounds.** Persian spelling hides the short vowels, so Whisper also listens in Tajik, which writes them. It does that twice, once slowed down. Each word is compared with its sound in `tools/syl.py`.
4. **Strict words.** Words the director corrected (`WATCH` in `tools/say.py`). One wrong vowel fails the whole take.

Never teach the check to forgive a spelling that hides a wrong vowel. It once accepted «قول» for «غول», and a wrong word got through.

**What it can't do:** judge accent or feeling. A Persian speaker always has the last word. It can also be too strict: episode 2 was approved by ear before the check existed, and it still fails on small things («فقط», one line measured as too fast).

To look closer: `tools/pace.py` (speed per line), `tools/syllables.py` and `tools/formant.py` (which vowel it really is).

## When a line is wrong

- **Film another whole take.** A single word pasted in always shows.
- A good sentence that is only a bit fast may be slowed as a whole, to 0.88 at most, best under the anime.
- If a word keeps coming out wrong, say it another way.
- Never cut a word before its sound has died away. A question at the end of a scene needs 0.4 seconds of air after it.
