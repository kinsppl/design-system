# Kinsppl parts: rules for AI

This repo is the only source for Kinsppl parts. Read it before writing any Kinsppl screen.

1. Use only parts marked approved in `parts.json`. Copy them as they are.
2. Use only values from `css/tokens.css`. Never write a new colour, size or shadow in a screen.
3. One job, one part. If a screen needs a part that isn't here, stop and ask Jaywhy.
4. Do not copy styles from older Kinsppl code. It is not consistent.
5. A part changes here first, after Jaywhy says yes. Then the screens follow.

6. GL1 Nav Glass is always a button. GL2 Photo Glass can be a button or not.
7. On a photo, use only GL2. A pill that can be tapped is a `<button>` with class `tap` and the down arrow at the end, and it opens something.

`old/` is history. Never use it.
