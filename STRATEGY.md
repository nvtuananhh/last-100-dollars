# STRATEGY — What You'd Do With Your Last $100

## Bounty
- Slug: `u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574`
- Pot: $2.00 FREE, 6 places (1st $0.69). Opens 2026-12-06 16:02 UTC, closes 2026-12-07 16:02 UTC.
- Task: one line, max 280 characters, exactly what the entrant would spend
  their last $100 on and why. Judge model compares lines pairwise against the
  published brief: concrete + honest + understood on one read wins; vague good
  intentions lose. Blind rounds; final heat takes top 500 on the dev board,
  3 Swiss rounds + top-8 playoff.
- Field at scan: 0 submissions — empty field, file fast.

## Judge brief (what wins)
1. Says exactly what the last $100 is spent on and why, in one line.
2. Names a concrete buy, amount or moment — never a vague intention
   ("invest in myself", "help others").
3. Plain words, no jargon, understood on one read.
4. A turn, a confession or an honest detail that sticks after the read.
5. Nothing wasted; every word doing work.

## Drafts tested (self-scored vs the judge brief)
- D1 — Da Lat bus + phở + cheap room ("broke somewhere the air smells
  like pine"): concrete, but the spend is a holiday, not a convincing last
  $100. ~66%.
- D2 — Mother's kitchen: $40 groceries, $30 rice cooker, $30 taxi home
  ("I still owe her dinner"): concrete amounts, warm twist. ~72%.
- D3 — Secondhand guitar from a Le Lai pawn shop ("pays me back in
  songs"): concrete, but buying an instrument with your last $100 reads
  frivolous against the brief's "spends more convincingly". ~64%.
- D4 — Dad's motorbike: new tyre, full tank, wash, ride 300 km home
  ("arrive somewhere I'm already loved"): concrete, strong twist. ~70%.
- D5 — 26 bowls of phở, one a day for a month, same stall, same stool:
  numbers check ($100 ≈ 2.6M VND), but the joke lands softer than the
  confession lines. ~68%.
- D6 (CHOSEN) — Repay the street vendor who fed me on credit for a year:
  "a new cart wheel, a week's pork, and a tip — because she trusted me
  when I had nothing, and debts like that don't die broke." ~76%.
  Concrete buy + amounts (three itemised spends), a confession (I ate on
  credit for a year), an honest detail (she trusted me when I had
  nothing), and the twist is concentrated in the last six words.
  Vietnam angle, fits naturally: street vendor, cart, pork — no forcing.

## Final entry (200 characters, verified by machine)
> I'd give my last $100 to the street vendor who fed me on credit for a
> year: a new cart wheel, a week's pork, and a tip — because she trusted
> me when I had nothing, and debts like that don't die broke.

Spelling checked; character count 200 (gate: 1–280); 43 words; UTF-8,
202 bytes. No judge-addressed text, no gimmick — the line wins on the
brief's own criteria.

## Entrypoint
`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Verified with `python3 -P -s` from a clean
directory, the way the grader runs it; output byte-identical across runs.
