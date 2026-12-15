# Technically True: The Late Excuse

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/WaterRainCat/technically-true-late/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/WaterRainCat/technically-true-late/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

Entry for the [make.fun bounty "Technically True: The Late Excuse Open"](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80): a program that writes one late excuse, at most 180 characters, built on a statement that is technically true.

## The entry

> Sorry I'm late. In the last hour alone I traveled roughly 107,000 kilometers around the Sun — and I still missed the start.

123 characters, one line.

## Why it is technically true

Earth orbits the Sun at about 29.78 kilometers per second. Multiply by the 3,600 seconds in an hour and every person on the planet covers roughly 107,208 kilometers of orbital path per hour — rounded, honestly, to "roughly 107,000 kilometers." The claim needs no special identity, no trip, and no equipment: it holds for anyone who spent the last hour on Earth, whether they were commuting, sleeping, or standing in the doorway rehearsing this excuse. And "I still missed the start" is true by the premise of being late. Nothing in the line is a lie, an exaggeration, or a metaphor.

## Why it works as an excuse

The comedy is pure scale mismatch, delivered deadpan. A six-figure commute is offered as mitigation for missing a start time by minutes, as if distance traveled were the thing being apologized for. "Alone" quietly implies every previous hour was just as far; "still" concedes the failure after the huge number. There is no traffic, no alarm clock, and no jargon to explain — it can be said flatly in a doorway, and the listener does the arithmetic a beat later.

## How it works

`main.py` (Python standard library only, no network, no randomness) writes the line to `<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output/entry.txt`). Before writing it validates the line against the gate — 1–180 characters, single line, non-blank, no leading or trailing whitespace — and after writing it reads the file back and re-validates, failing loudly on any mismatch. The output is fully deterministic: two runs produce byte-identical files.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
