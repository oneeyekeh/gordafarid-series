# Prompting the video model

Persian talk is filmed with **Muse Video 2** (720p, vertical), then sharpened to 1080p. The exact prompts behind every take we used are in [`episodes/prompts/`](../episodes/prompts).

## What works

- **One prompt per scene, everybody's lines in it.** 16 to 22 seconds. About 75 words fit in 30 seconds. More than that and it rushes and mixes up the last lines.
- **Plain Persian script.** No Latin letters, no CAPITALS. Add vowel marks only to a word it gets wrong: «نِمی‌دَم», «مُزاحِم بِشَم», «خُرُپُف».
- **Pictures:** first the start frame (exact place, people, clothes and light), then one face for each person, then a prop if it is needed.
- **Say how they talk:** "the everyday Tehran accent of young native speakers, relaxed and fluent, soft connected words, never read out word by word", "every word is clear and finished".
- **Say how they reply:** "the very instant she finishes, almost on top of her last word". Mark each wanted pause as (beat).
- **Describe each voice,** or it drifts. Gordafarid: "a low, husky, raspy woman's voice, dry and warm, always lower than Mina's". Manizheh: "low, cool, deadpan adult voice".
- **Hold the picture still:** "she stays leaning on her crossed arms the whole time", "clothes completely plain", "hands never near the lens".
- "Exact dialogue, only these lines, this order, one time each, nothing added."

## What fails

- Asking for fast talk. The words run together.
- Full vowel marks, Latin spelling and capitals on every line. It reads word by word with the wrong stress.
- Splitting a word into slow beats («قابلمه»). It adds a vowel.
- The name «سهراب» early in the script. It says "Sahrab". Open with «این،» and a look. Write it as «این سُهراب» and add: "the name سُهراب is SOH-rob: the first vowel is a clear round o, never a".
- "The language" left out. It slips into English.
- Two reference videos at once.
- Patching single words from other takes, or another voice on top.
- Living directors' names. Describe the craft instead.
