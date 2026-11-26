# texts-from-your-future-self

[![make.fun · u-motasimfuad-texts-from-your-future-self-dd44595e](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![rank](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/museweilejing923/texts-from-your-future-self/rank.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![reward](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/museweilejing923/texts-from-your-future-self/reward.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)

## The entry

> Future you here. Good news: we finally learned to cook. Bad news: the smoke alarm is now our dinner bell.

105 characters, against a 200-character limit.

## Why this line works

It is a progress report that takes its own good news back. "Future you here" sets up a check-in from the person you will become, and the first half delivers a genuine win: we finally learned to cook. Then the second half quietly cancels it — the smoke alarm is now our dinner bell — so the cooking is still a disaster, only now it runs on a schedule. Nothing really improved; the failure just got louder and more regular.

The joke stays clear of the worn-out angles — still broke, still tired — and picks one concrete detail instead: a kitchen where the alarm has stopped being a warning and started being the clock. The punchline is the last two words, "dinner bell", which turn an emergency device into a household routine. It reads like a real text because it is short, specific, and stops before it explains itself; everything the reader needs is inside the message.

There is a second, quieter joke underneath the first: the future self sounds proud. "We finally learned to cook" is the voice of someone who believes the story is a success story, and the smoke alarm is the detail that gives them away. The sender never notices the contradiction, which is exactly why the line feels like a text from a real person rather than a joke written for an audience.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`.

## How it works

`main.py` keeps the entry as two halves joined with a single space, then runs it through a table of twelve named rules before writing anything. The first rule that fails prints its reason to stderr and exits 1, so a bad line never produces an output file. The rules fall into three groups:

- **Shape:** the line is not blank, stays within 200 characters, has trimmed edges, no control characters, no double spaces, a single line, real letters, and at least four words.
- **Voice:** it is written as the future self, carries both a good-news and a bad-news turn, and never leans on the stale broke or tired angles.
- **Ending:** it closes with a full stop.

The script is deterministic — no network, no randomness, no clock — so every run writes byte-identical output. A failed run writes its reason to stderr and exits 1 without touching the output file, which means the entry on disk, when it exists, has always passed all twelve rules.
