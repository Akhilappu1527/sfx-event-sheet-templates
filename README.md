# SFX Event Sheet Templates

Copy-paste sound design planning sheets for short video edits. An event sheet
lists every sound before you edit, so no visual action lands silent and no
transition is left to chance.

## Templates

- [Basic event sheet](templates/basic-event-sheet.md) - time, action, sound, level
- [Poster film sheet](templates/poster-film-sheet.md) - 15 to 30 second poster edits
- [Product launch sheet](templates/product-launch-sheet.md) - timed cues for a 20 second launch film
- [Product launch / tech reveal sheet](templates/product-launch-reveal-sheet.md) - 40 second reveal with silence-before-reveal cue
- [Talking-head sheet](templates/talking-head-sheet.md) - captions, pops, whooshes

## Core rules

1. Every visual action gets a sound: click, pop, whoosh, hit or silence.
2. A whoosh ends exactly on the cut, never after it.
3. Silence before a big hit makes the hit feel twice as large.
4. Rotate palettes: never reuse the same pop/click/whoosh set two edits in a row.
5. Final loudness about -14 LUFS integrated, true peak below -1 dBTP.

Worked example: [30 second poster film](examples/30s-poster-film.md).
Companion to [cinematic-poster-video-editing](https://github.com/Akhilappu1527/cinematic-poster-video-editing).

## Verify your export

Install the checker dependency and run the quality gates:

```bash
pip install -r requirements.txt
poster-check export.mp4 --loudness --motion
```

Details: [docs/using-poster-check.md](docs/using-poster-check.md).

## Licence

MIT.
