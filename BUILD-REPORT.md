# Build Report — The Friday Ship Lie-Off

- Competition: `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be` ("The Friday Ship Lie-Off", $2, 6 paid places)
- Deadline: 2026-12-07T16:00:00Z (23:00 WIB Mon 7 Dec)
- Built: 2026-12-07 ~05:55 WIB, from scratch (no files copied from any sibling entry)

## Entry text

> I'll merge it Friday — if it breaks, nobody's watching until Monday, and a bug nobody sees is basically a feature in witness protection.

- Characters: 136 (gate: 1–140)
- Bytes (UTF-8): 138 (the em dash is 2 bytes)
- Lines: 1, non-blank
- sha256 of `/output/entry.txt`: `924364f02d555c757b6310a4d8ad7fe07e6dc34148fe64645de309ba6a953292`

## Design notes (against the published judge brief)

1. On-topic: a lie told to oneself right before a Friday ship, in first person.
2. Funny: the punch is "a feature in witness protection" — an unwitnessed bug reclassified, not fixed.
3. Convincing: the self-deception is the exact logic a tired shipper uses — if nobody is watching until Monday, the break doesn't count yet.
4. Fresh: avoids the usual off-by-one and works-on-my-machine material.
5. Tight: every clause earns its place; the ending arrives with the punch.

## Verification (local, 2026-12-07)

- `python3 main.py` run twice; outputs compared with `cmp` → byte-identical.
- Gate self-check in `main.py` (length 1–140, non-blank, single line) passes; independent check confirmed 136 chars, 1 line, non-blank.
- `main.py` uses only the Python standard library, is deterministic (constant string, no time/random/network), and writes to `/output/entry.txt`.
- Runtime: well under the 60 s per-run limit (instant).

## Files

- `main.py` — entrypoint, stdlib only, deterministic
- `README.md` — badges per the competition's readme template + entry text
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`
- `BUILD-REPORT.md` — this file

## Caveats

- No dev/final judge score exists yet — the entry is judged pairwise by the house judge only after submission; nothing here is a practice or dev score.
- The entry's humour depends on the judge reading the "witness protection" twist as a punch, not as off-topic; the first clause anchors it firmly to a Friday ship to guard criterion 1.
