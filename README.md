# Tiny Robot Coffee Buddy Art Jam

[![Bounty](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/c/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![Rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/putriwindiasty22/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/rank.svg)](https://make.fun/c/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![Reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/putriwindiasty22/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/reward.svg)](https://make.fun/c/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

## The picture

A tiny mint-teal robot buddy stands on a warm wooden table, beaming with
big glowing eyes, rosy blush cheeks, and a happy open smile. Its little arms
reach forward to hold a white coffee cup with both hands — a red stripe
around the cup, a heart drawn in the latte foam, and soft curls of steam
rising from the hot coffee. A glowing amber antenna ball bobs above its
rounded head, three coloured buttons and a pink heart decorate its belly,
and scattered coffee beans rest on the table around its feet. The whole
scene glows in a warm cream-and-peach palette with soft bokeh dots and
sparkles, drawn in a clean, cozy indie-game art style that reads clearly
even at icon size. The finished image is one square 1024x1024 PNG, well
under the 1 MiB gate limit, with the robot and its coffee cup as the
clear subject of the frame.

## How it works

- `gen.py` draws the picture procedurally with Pillow (Python 3, no
  external assets, no network): a warm gradient background with a soft sun
  glow, the robot (antenna, dome head, face screen, eyes, smile, blush,
  body, buttons, heart, arms, feet), the steaming coffee cup with its
  saucer, and coffee beans on the wooden table. Everything is drawn at 2x
  supersampling and downscaled to a crisp 1024x1024, then saved as
  `entry.png` (PNG, under 1 MiB).
- `main.ts` (Node 24, no dependencies) copies `entry.png` to
  `$OUTPUT_DIR/entry.png` (default `/output`), creating the directory
  first, and verifies the result is a valid PNG of exactly 1024x1024 and
  at most 1 MiB.

Run it:

```sh
python3 gen.py        # regenerate entry.png
OUTPUT_DIR=./output node main.ts
```

## Referral

Referral code: `j9d1a2d9`

## License

MIT — see [LICENSE](LICENSE).
