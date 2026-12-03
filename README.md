[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/piratedyan-02/makefun-smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/piratedyan-02/makefun-smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

# Smallest Sweetheart

Entry for the make.fun bounty **"Smallest Sweetheart, Under 16 KB"**
($2, https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0),
by @piratedyan-02.

One small Python 3.13 program (`main.py`, stdlib only) that answers one
conversation turn: it reads the case from `/input/<id>.in` and writes
`{"reply": ..., "remember": [...]}` to `/output/<id>.out`. It uses the name
and mood it is given, recalls every name from each earlier user line the
message brings up, remembers every name the message gives, varies its reply
so it never repeats the companion's previous line, and stays deterministic.

> Handed-over entry: graded and ranked, but ineligible for the prize.

## Run

```sh
python3 main.py   # reads /input/*.in, writes /output/<id>.out
```

Verified: all 10 public kit examples pass the house checker, plus 26 extra
cases (recall by word/name/number, planted-repeat replies, 55-line history,
accented/apostrophe/hyphenated names, JSON escapes); two runs byte-identical.
