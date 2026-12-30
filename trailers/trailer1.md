# Trailer 1: the whole series in 40 seconds

**Made Dec 29. Version 3, approved.** Vertical, 40 seconds. Nobody talks. Everything is anime, cut to the beat.

| Seconds | What we see | Music |
|---|---|---|
| 0 to 8 | The tea shakes. Her eyes in the dark. Heels in the rain. She takes her helmet off the hook. An old book opens. Two ancient riders in her eye | Quiet, a few plucked notes |
| 8 to 20 | The old painting comes alive and turns into the motorbike duel. Her hair flies out. Twenty headlights. The tunnel comes down | The drop, on the first clash |
| 20 to 24 | The torn page over an empty sky. Father and son at the quarry | One lonely flute |
| 24 to 36 | The race, the machine, the four of them walking, her charge | The biggest part |
| 36 to 40 | A glass of tea, still. The title «گردآفرید» | One last hit, then silence |

**Made with:** [`trailer1.py`](trailer1.py) (the cut), [`trailer1_music.py`](trailer1_music.py) (the music, cut to 40 seconds), [`trailer1_stills.py`](trailer1_stills.py) (two close-ups made from pictures) and [these prompts](prompts/trailer1.md). How to make the next one: [the trailer guide](../guides/trailer.md).

## Versions

| Try | What changed | Verdict |
|---|---|---|
| 1 | First cut | "Find the bugs." There were nine |
| 2 | All nine fixed | One more: her face showed inside the empty helmet |
| 3 | That shot now ends before the face appears | Approved, "yes, save it" |

## The bugs, so they don't come back

- A falling drop of tea played backwards.
- Two frames of the next shot left at the end of a shot.
- A phone passing through a car roof.
- The Persian book opened from the wrong side. It opens from the right.
- The dots of the title touched the glass.
- Three riders in her eye, dressed like modern jockeys. There should be two ancient ones.
- The opening was too quiet to hear on a phone.
- An invented scar on her cheek, and no nose ring.
- The tiger rider was twice as big as everyone else.
- She charged with no helmet, one shot before the helmet flies off.
- A face inside the empty helmet. The prompt asked for a reflection in the visor, and that helmet has no visor.
