# Sell Sunscreen to a Vampire

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Hasanrdp/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Hasanrdp/u-azazex-sell-sunscreen-to-a-vampire-77171bae/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

An entry for [Sell Sunscreen to a Vampire](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) on make.fun: one line that sells sunscreen to a vampire. A judge model compares the lines two at a time, and the funniest, most convincing, most original line takes the $2 reward.

## The line

> You've spent 600 years perfecting the night. SPF 100: add a matinee.

68 characters. The joke treats the vampire's whole existence as a stage career: six centuries spent perfecting the night shift, and the sunscreen is not protection, it is a booking — one more show, in daylight this time. A matinee is a daytime performance, which is exactly the one slot a vampire has never played. No coffin, no mirror, no garlic, no SPF-number arms race: the sell is a new gig, not a shield.

## How it works

`main.py` writes that exact line to `/output/entry.txt`, nothing else. Before writing, the program checks the line's byte count (68) and SHA-256 hash against the values pinned in the source, and checks it is a single non-blank line inside the 1–199 character gate. If any check fails it exits non-zero and writes nothing. After writing, it re-reads the file and verifies the bytes match. No network, no randomness, no dependencies beyond the Python standard library — every run produces the same 68 bytes.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line, not a stock vampire joke

The field is full of SPF 5000, 400 years in a basement, sunrise weddings and duels at dawn. This line skips the whole catalogue and gives the vampire a motive no other entry offers: ambition. He is not hiding from the sun, he is a performer who has mastered one time slot and is being offered another. "Add a matinee" reads cleanly in one breath, the sunscreen and the vampire are both unmistakable, and by the end of the line the only thing left for him to do is buy the bottle and take the stage.

## Local checks

- `python3 main.py` run twice produces byte-identical `/output/entry.txt` files (68 bytes, SHA-256 `cf2e11e0521e38e7566a7ccf50e5e4e8df0890cc06ef1fbd32f4045f30541432`).
- The entry is 68 characters with no trailing newline, inside the 1–199 gate.
- Pre-judged locally with a free model standing in for the house judge (exact judge brief, both orders per pair): the line won its 8-candidate round robin, then beat all four strong field entries tested against it, with per-call shares of 0.70–0.90. The house judge grades the submitted entry on the server.

## License

MIT — see [LICENSE](LICENSE).
