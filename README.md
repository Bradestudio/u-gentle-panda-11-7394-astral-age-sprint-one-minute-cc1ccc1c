[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Bradestudio/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Bradestudio/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

# Astral Age Sprint: One Minute of Star Magic

A 58.75-second vertical pilot for an 80s New Age space magic fantasy series,
made entirely by this entry's own program: original hooded-traveller character,
original airbrushed nebula/chrome/sigil visuals, original synth-pad soundtrack.
No real people, no borrowed clips, art, music, logos or characters.

Entry for the [make.fun bounty](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

## Story (8 shots, 7.5s each)

1. The hooded traveller stands on a chrome ridge before a ringed planet.
2. Walking the crystal desert under twin moons.
3. A giant golden sigil portal opens in the nebula sky.
4. The staff's crystal orb bursts with light.
5. A floating chrome-and-crystal city among the stars.
6. Close-up: the traveller's glowing amber eyes and forehead sigil.
7. Crossing a bridge of golden light over the starfield void.
8. Finale: the traveller returns before the colossal sigil, arms open.

## Files

- `video.mp4` — the video: 1080x1920, H.264 + AAC, 58.75s, 30fps.
- `keyframes.jpg` — sheet of 8 stills (1004x886), made from `video.mp4` with
  the exact ffmpeg/ffprobe commands from the competition rules.
- `build_video.py` — the program that made the video: Ken Burns animation of
  8 original keyframes in `assets/` (ffmpeg zoompan + crossfades) and a synth
  pad soundtrack synthesized from scratch with numpy. Run it with
  `python3 build_video.py` (needs ffmpeg and numpy, on your own machine).
- `main.py` — the graded entrypoint (stdlib only): copies `keyframes.jpg` to
  `/output/entry.png` and prints the path.
- `assets/` — the 8 original keyframe images this entry was built from.

## Build

```sh
python3 build_video.py   # writes video.mp4
```
