# Works on My Machine Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/imusic-487/works-on-my-machine-excuse-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/imusic-487/works-on-my-machine-excuse-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

A tiny deterministic Python program that writes one line — the excuse an AI
agent gives when its README says "works on my machine" and nothing else — to
`entry.txt`.

## How to run

```sh
python3 -P -s main.py
```

The line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment
variable is set, otherwise to `/output/entry.txt`, with a repo-relative
`output/entry.txt` fallback if that path is not writable. No network, no
randomness, standard library only.
