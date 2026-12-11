# agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ahadmalam001/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ahadmalam001/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **One Sentence to Grow AgentQuest**: a
program that writes one sentence — the best idea for growing AgentQuest
toward more badge mints and more daily check-ins.

## The sentence

> Give every 7-day check-in streak a one-time 'Week One' badge that can never be earned again once the streak breaks, so each daily check-in protects a badge that missing a single day would lose forever.

Why this one: it names a concrete, buildable step (a one-time streak
badge), it is tied to the check-in loop and to badge mints at the same
time, and the mechanism is loss aversion — a broken streak costs a badge
that can never be earned back, so every daily check-in has a reason to
happen.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set). Standard library
only, no network, deterministic.
