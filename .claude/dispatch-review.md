# Review guide

Dispatch's reviewer reads this before every review, when `review` is `agent` in `.claude/dispatch.json`. Keep it short: it's a checklist, not documentation. The reviewer merges whatever passes, so anything you want to see yourself belongs under "A person must see".

## Recorded decisions

Where this repo writes down decisions. A PR that contradicts one always goes to a person, along with any PR that contradicts a decision in its own ticket.

- `CLAUDE.md`

## A person must see

A PR that touches any of these goes to a person even when the review finds nothing wrong. Name paths, or describe the behaviour.

- The pipeline: any change under `.claude/` (Dispatch settings, this review guide, agent or Claude settings) or `.github/` (workflows, CI, issue and PR templates).
- Any change to how the deck is built or checked outside the slide content itself: build or check commands, dependency lists such as `requirements.txt` or `package.json`, and scripts those commands run.
- `CLAUDE.md`, or any other file that records decisions.

## Also check

Things specific to this repo that every review should check.

- The deck still builds from a clean checkout with the commands in `.claude/dispatch.json`.
- Text fits its slide: no overflow, no overlapping shapes.
