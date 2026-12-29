# JY Not design system: rules for AI

Two brands share these parts. Kinsppl is light. Bluejesus is dark.

This repo is the only source for the parts of both brands. Read it before writing any screen.

1. Use only parts listed in `parts.json`. Copy them as they are.
2. Use only values from `css/tokens.css`. Never write a new colour, size or shadow in a screen.
3. One job, one part. If a screen needs a part that isn't here, do not invent one in the screen. Decide with rule 19, add it here, then use it.
4. Do not copy styles from older Kinsppl code. It is not consistent.
5. A part changes here first, after Jaywhy says yes. Then the screens follow.

6. Text is navy (`--navy`), or white on photos and dark buttons. Never black or grey. Softer helper text is `--quiet`.
7. GL1 Nav Glass is always a button. GL2 Photo Glass can be a button or not.
8. On a photo, use only GL2. A pill that can be tapped is a `<button>` with class `tap` and the down arrow at the end, and it opens something.
9. Two-line titles and names use M3 Rise (`data-lines="2"`): a third line moves up, never sideways. One-line text and pill rows that are too long use M1 Slide. It moves by itself, by finger and by mouse drag. Never cut text with "…" and never write a new animation for it.
10. On a photo card, use only the `--t-` type sizes in `css/tokens.css`.
11. C1 and C8 share one frame: outline, size, fade, heart, title, text styles. Change it once, in `.card`.
12. Never put text or glass over a face. On C8 the name and one-liner are at the top, the pills and experiences at the bottom.
13. C8 always shows the experiences that person offers (C9). Never remove them: they tell a guest what they can do with this person.
14. Every label in a button, pill or row sits in `<span class="t">`, so it is truly centred.
15. Never lead a guest to an empty page: a choice with no results is off, and the main button says how many results it shows.
16. Sign up and sign in are one form over the page the guest is on: S1 Sheet on phones, S2 Modal on wide screens. After it, bring the guest back to exactly where they were.
17. Signed in, the top right is always N5 Profile Pill (photo circle and down arrow), never initials. The shape of a profile photo says who it is. Finder: circle, no seal. Kinsperson: tile with the seal. Never swap them.

18. Text on a page uses only the five `--p-` styles. Gaps are 4, 8, 12, 16 or 24.
19. Two versions of one part (Jaywhy's and the designer's): what Jaywhy approved wins. Only the designer has it: keep hers, in this style. Neither: the simplest one for the guest.
20. A screen is right only when `python3 tools/check.py page.html` says PASS. Fix every FAIL before showing it.
21. Pictures come from `assets/images/`. I1 Place Drawing only when the experience is at that kind of place. Otherwise I2 Light Art. I3 People Photo only in mock-ups, never on the live site: a guest would think those people are the Kinsperson.
22. A light picture needs `drawn` on the card, so white words stay readable.
23. One part, two modes. Dark is `class="dark-mode"` on `<body>` with `css/dark.css` loaded last. The HTML and classes are the same in both. Never write a dark colour in a product, and never make a second part for dark.
24. In dark mode the names keep their job, not their colour: `--navy` is text and the main action (white), `--white` is a raised surface (lighter navy), `--page` is navy, never black. So rule 6 reads: text is white, and navy on white buttons.
25. When a part changes, change it in both modes. Check both: `python3 tools/check.py index.html` and `python3 tools/check.py --dark index.html`.
26. Read `rules.json` before you design a screen or write its words. It holds the rules for deciding, buttons, layout, words, behavior, pictures and each brand. After a change there, run `python3 tools/rules.py`.
27. A new decision goes into `rules.json` in the same change that uses it, so it is never only in a chat.
28. Never use a code again after its part is gone (`retired` in `parts.json`).
29. An example of one brand shows only in its own mode: `only-light` for Kinsppl, `only-dark` for Bluejesus. Never show Bluejesus in light.
30. Kinsmusic parts are in `css/music.css`, inside `class="km"`. They are light only. A song title or a place name that is too long uses M1 Slide.
31. Every part has one `home` in `parts.json`: shared, kinsppl, kinsmusic or map. On `index.html` it sits in a section with the same `data-in`. A second product needs it: move it to shared, never copy it.
32. The same part with a different look per product is one entry in the section `differs`, each look under its product name.

`old/` is history. Never use it.
