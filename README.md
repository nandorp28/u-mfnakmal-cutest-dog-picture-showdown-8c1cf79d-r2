# Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/nandorp28/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-r2/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/nandorp28/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-r2/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) on make.fun.

## The picture

A fresh, original AI-generated portrait of a tiny fluffy white puppy in a
little yellow raincoat with a daisy tucked by its ear, looking up at the
camera with a joyful open-mouth smile against a clean pale-blue sky. The
dog fills the frame and is unmistakably the subject: one clear idea (a
puppy happy after the rain), big glossy eyes, soft light, and nothing
distracting in the background.

Built to the judge's brief, in priority order: a genuinely cute dog at
the centre (1), a joyful expression that makes you smile — open mouth,
tongue out, huge glossy eyes (2), one clear subject with intentional
framing (3), soft well-suited light and finish (4), and a fresh idea
rather than a stock cute-dog portrait — raincoat plus daisy (5).

## How it works

`main.py` (Python standard library only — no Pillow, no network) reads
the shipped binary image `dog.png` and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, after validating the PNG magic, the
1 MiB size gate and the 1024×1024 dimension gate, then verifies the
write landed whole. Deterministic: repeated runs are byte-identical.

## The image

- `dog.png` — 1024×1024 px PNG, 1,016,271 bytes (gate: ≤ 1,048,576 bytes)
- SHA-256: `31a6c9e495017d001651e0661c3486560fb8caad3df37d5b992bba040821ff62`

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png
```
