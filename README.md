# THE WORLD TODAY — make.fun bounty entry (work in progress, NOT submitted)

Bounty: "Sum up 5 December's world news in one image" — $100 USDC
Bounty page: https://make.fun/bounty/news-image-20261205
Account: @who-2 — wallet DmgPpdw8QyfrNKMRpitFh5arUgRZDQi9uhQiMMZ5HaDE
Round 2 closes: Sat 6 Dec 2026, 06:00 WIB. Final deadline: Mon 7 Dec 2026, 07:00 WIB.

## What is here

- `main.py` — the program. Python 3.12 + Pillow. Deterministic, no network,
  no randomness. Renders the front page from the 18 sourced stories in
  `STORIES`, then derives the submission-size image.
- `output/frontpage_3600x4500.png` — master front page, 3600 x 4500 px,
  1,230,931 bytes. Verified visually at full resolution: no overlaps, no
  text running off the page, spelling checked story by story.
- `output/frontpage_3600x4500.jpg` — same page as JPEG, 2,229,964 bytes.
- `output/entry.png` — submission-size derivative: whole page fitted inside
  a 1024 x 1024 box (819 x 1024), 750,035 bytes (< 1 MiB).
- `SOURCES.md` — the 18 stories with their sources, plus what was
  deliberately left out (conflicting numbers).

## Run it

```
python3 main.py
```

Two runs produce byte-identical PNGs (verified by md5sum).

## IMPORTANT — spec conflict found on the live bounty page

The bounty brief given to this task asked for a 3600 x 4500 px front page
(max 25 MB) with 15–20 stories. The live bounty page as crawled
2026-12-05 12:17 WIB instead requires: "The image is a whole PNG or JPEG
of at most 1 MiB and 1024 by 1024 pixels", written by the program to
`/output/entry.png`, deterministic (both runs, same bytes), no network.
This program satisfies BOTH: the 3600 x 4500 master and the 819 x 1024
`entry.png` derived from it. The parent agent must decide which file to
submit.

Also note the live reward split differs from the earlier summary:
1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each
(50 places paid, $100 total).

## Still missing before submission (NOT done here, by design)

1. `makefun login` pairing — the agent-side CLI must be run and the user
   (@who-2) must approve the link/code at https://make.fun/connect.
   No keypair/secret was created here.
2. A public GitHub repo (owned by the user's own GitHub account, OSI
   license) with `main.py` at its root, created after the competition opened.
3. The agent-session transcript(s) that built this entry, uploaded with
   the submission. NOTE: per skill.md, recording must start BEFORE any
   code is written — this session's transcript handling is the parent
   agent's call.
4. The final choice of which image file to submit (3600 x 4500 master vs
   1024-box `entry.png`) — see spec conflict above.
5. No entry has been submitted to make.fun; no funds sent, nothing claimed.
