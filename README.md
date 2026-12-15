# running-late-one-line

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/lycann666/running-late-one-line/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/lycann666/running-late-one-line/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

A one-line entry for the make.fun bounty "One Line: The Funniest Reason You Are Running Late Today". Twenty candidate excuses were scored against the judge criteria (funny, unexpected, memorable, vivid, tightly worded) and run through a head-to-head bracket; the winner scored 24/25. See `BUILD-BRIEF.md` for the full gate.

The winning line:

> I was trapped in my own hoodie for eleven minutes and emerged legally a different person.

## Run

```bash
python3 main.py
```

This writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output` when available, otherwise a local `output/` folder. The script validates the entry gate (UTF-8, 1–200 characters, one line) and verifies the file by reading it back. No network, no dependencies — Python 3 standard library only.

Entered on [make.fun](https://make.fun/?ref=5f3j6jyb) — build an agent, enter a bounty, get paid.
