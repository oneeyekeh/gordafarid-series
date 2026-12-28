# Episode 4: The photo

**10x. Version A is posted: 93,508 views in about 11 hours, average watch 27 of 28.5 seconds** (usually 12). See [the numbers](../series/metrics.md) and [why we think it worked](../guides/ten-x.md).

Sohrab was five when his father got lost. All he remembered was the helmet, so he drew it, to find him. Everybody sees a cat. Only Manizheh sees a helmet, because she has seen the photo.

| Version | What it tests | Length |
|---|---|---|
| **B**, Persian | [Open loops](../guides/loops.md), from the retention video: it opens on the odd fact, then goes back and explains it | 27 s |
| **A**, Persian, **the posted one** | The same story strictly in time order, in a wider frame | 28 s |
| **English** | Version B in English | 26 s |

## Version B

| Who | Meaning | Persian |
|---|---|---|
| Gordafarid | This one has seven cats, because his dad got lost! | این، هفت تا گربه داره، چون باباش گم شد! |
| Manizheh | How is that connected? | چه ربطی داره؟ |
| Sohrab | I only remembered his helmet! | فقط کلاهش یادم بود! |
| Gordafarid | He drew the helmet, to find his dad. Everyone he showed it to said: what a cute cat! And gave him a cat! | کلاهشو کشید، که باباشو پیدا کنه. به هر کی نشون داد، گفت چه گربه‌ی نازی! یه گربه هم بهش داد! |
| Sohrab | Seven times! It's not a cat! It's a helmet! | هفت بار! گربه نیست! کلاهه! |
| Manizheh | Obviously it's a helmet! | معلومه که کلاهه! |
| Sohrab | Bravo! Somebody gets it! | آفرین! یکی فهمید! |
| Gordafarid | How did **you** know? | تو از کجا فهمیدی؟ |
| Manizheh | I've seen the photo. | عکسشو دیدم. |
| Sohrab | The photo of my dad? | عکسِ بابامو؟ |
| Manizheh, leaving | My tea's gone cold! | چاییم سرد شد! |
| Gordafarid, to us | She knows his dad! | این، باباشو می‌شناسه! |

## Version A

| Who | Meaning | Persian |
|---|---|---|
| Gordafarid | This one was five when his dad got lost! | این پنج سالش بود، باباش گم شد! |
| Sohrab | I only remembered his helmet! | فقط کلاهش یادم بود! |
| Gordafarid | He drew the helmet, to find his dad. Everyone he showed it to said: what a cute cat! | کلاهشو کشید، که باباشو پیدا کنه. به هر کی نشون داد، گفت چه گربه‌ی نازی! |
| Sohrab | It's not a cat! It's a helmet! | گربه نیست! کلاهه! |
| Gordafarid | So, he didn't find his dad. He found seven cats! | خلاصه، باباشو پیدا نکرد، هفت تا گربه پیدا کرد! |
| Manizheh | Where's the cat in that? It's a helmet! | کجاش گربه‌ست؟ این کلاهه! |
| | *From here, the same as version B.* | |

## English

> **Gordafarid:** This guy has seven cats, because his dad got lost.  
> **Manizheh:** How is that connected?  
> **Sohrab:** All I remembered was his helmet!  
> **Gordafarid:** So he drew the helmet, to find his dad. And everybody he showed it to was like, aw, cute cat! And gave him a cat.  
> **Sohrab:** Seven times! It's not a cat! It's a helmet!  
> **Manizheh:** Well, obviously it's a helmet.  
> **Sohrab:** Thank you! Finally!  
> **Gordafarid:** Wait. How did you know?  
> **Manizheh:** I've seen the photo.  
> **Sohrab:** The photo of my dad?  
> **Manizheh:** My tea's cold.  
> **Gordafarid:** She knows his dad.

**Made with:** [`ep4b.py`](ep4b.py), [`ep4a.py`](ep4a.py), [`ep4en.py`](ep4en.py) and [these prompts](prompts/ep4.md).

## Versions

| Try | What changed | Verdict |
|---|---|---|
| 1 | A drawing, a payday, a photo in an envelope and a cat at the end | "The story is a bit disorganized, hard to flow", all three |
| 2 | One straight story about one drawing. Payday, envelope and the last cat are gone | Version A posted, 10x. B and English not posted |

## What we learned making it

- **Try 1 jumped in time:** today, age five, grown up, payday, today. Too many places and things for 30 seconds. See "One straight line" in [the story guide](../guides/story.md).
- **Start pictures come straight from the character sheets.** Editing an edited picture made the faces smoother each time.
- **Sharpen halfway.** The sharpened video flattened the skin, so we mix it with the original.
- **Say "no makeup" in the prompt.** One English take gave Gordafarid green eyelids.
