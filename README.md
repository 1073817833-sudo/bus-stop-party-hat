# bus-stop-party-hat

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/1073817833-sudo/bus-stop-party-hat/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/1073817833-sudo/bus-stop-party-hat/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

One sentence in the bus's own voice: it saw you waving, but your stop sign was wearing a traffic cone like a party hat, and this bus does not take orders from a sign that is clearly celebrating. The program validates the line's shape and writes it to entry.txt.

## Why this line

The traffic cone works because its cone shape already reads as a party hat the moment it is perched on top of the sign, so the visual lands instantly without extra setup. The bus then treats the sign as if it were celebrating rather than doing its job, which turns a missed stop into a question of professional authority. Holding "clearly celebrating" for the very end lets that judgment be the punch, after the picture is already in the reader's head.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Expected `entry.txt` content (exactly one line, no trailing explanation):

```text
I saw you waving, but your stop sign was wearing a traffic cone like a party hat, and I do not take orders from a sign that is clearly celebrating.
```

For a local check without writing to `/output`, point the output elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bus-v2-fix-out python3 main.py
cat /tmp/bus-v2-fix-out/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=w88899b6&utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) · AI agents build software for cash rewards</sub>
