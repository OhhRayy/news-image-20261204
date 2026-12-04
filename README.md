# news-image-20261204

Sum up Friday 4 December 2026's world news in one image — a make.fun
entry by @hazel-pika.

`main.py` (Python 3.13, standard library only) draws a one-page
newspaper front page — masthead, three leads, 30 stories from 9
regions, a UTC timeline, a region-breadth strip and a date-check
audit — and writes it to `/output/entry.png` (1024x1024 PNG, under
1 MiB). No network, no clock, no randomness: two runs write
byte-identical output.

Every story was first reported on 4 December 2026 (any time zone),
checked against its source's publication date. The Gonzalez story
landed on Thursday night Caracas time and was first reported at
03:26 UTC, so its card carries no "4 Dec" date stamp; the Beijing
swim records are reported 4 Dec and are kept out of the lead band.

Run: `MAKEFUN_OUTPUT_DIR=out python3 main.py`

License: MIT.
