# Dispatch demo deck

This repo builds `dispatch-demo.pptx`, a PowerPoint deck that demos Dispatch. Dispatch builds it from GitHub Issues in this repo.

## Recorded decisions

- **Library:** python-pptx, pinned in `requirements.txt`. Python 3.13.
- **Build:** `python -m deck.build` from the repo root writes `dispatch-demo.pptx` at the repo root.
- **Layout:** `deck/build.py` loads every `deck/slides/NN_name.py` (two digits, underscore, name) in number order and calls its `build(prs, theme)`, which adds that section's slides. Other files in `deck/slides/` are ignored. A new section is a new file. `deck/build.py` doesn't change to add one.
- **Section numbers:** `00` title, `10` how it works, `20` the loop, `30`–`79` filler and other sections, `90` closing and meta.
- **Theme:** colors, fonts and layout helpers live in `deck/theme.py`. Slides use them rather than hard-coded values. The deck is 16:9.
- **The deck is committed.** Every PR that changes the slides commits a rebuilt `dispatch-demo.pptx`.
- **Merge conflicts on `dispatch-demo.pptx`:** never resolve them by hand. Take either side, run `python -m deck.build`, and commit the rebuilt file.
