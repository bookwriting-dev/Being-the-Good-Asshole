# Second Sanity Check: Report

Run on 15 Dec 2026 against `main` after PR 10. Nothing in the repository had changed since PR 10 merged, so this was a fresh, end-to-end read of all 19 tracks, the credits, the cover and the store metadata, looking for anything the first check missed. Dustin's AI-tell sweep rule (added 8 Dec, after PR 10) was applied for the first time.

**Result: no Blockers in the text.** 29 text edits applied in this PR (7 error fixes, 22 AI-tell removals), plus producer-guide updates. One placeholder in the credits still has to be filled before upload (see "Still open").

**Words after the fixes:** 77,912 (was 78,201), about 8 h 23 min at 155 wpm, counted with the rule written in the producer guide.

## Fixes: errors and inconsistencies

| Where | Finding | Fix |
|---|---|---|
| Ch6, Section 6.3 | "That is the twenty percent of Scott's playbook you should leave alone" contradicts Ch1 and Ch5, where the twenty percent is the part to *take* and the eighty percent is the part to leave. | "That is the part of Scott's playbook to leave alone." |
| Ch6, Section 6.3 | "A decline with nothing attached to it is not a decline" contradicts Ch3, where Setting 1 is exactly a decline with nothing attached. The point is about meetings. | "For a meeting, a decline with nothing attached reads as an absence …" |
| Ch10, Section 10.7 | "Five of them are spoken … The fifth … is written" sounds like a contradiction when heard. | "… The exception is Script Five, the formal-complaint framing, which is written …" (and in the companion). |
| Ch13, Section 13.1 | "Second time in her career." had no clear referent after the Q11 rewrite. | "Second time the level line has stopped her." |
| Ch14, Section 14.5 | The handover says the official tracker "has been wrong since March". By then that March was two years earlier. | "wrong for two years". Also "a quietly broken tracker" six years ago became "a tracker nobody had explained", since it was not broken then. |
| Ch10, Section 10.5 | Two colons in one sentence. | Second colon made a comma. |
| Producer guide | It said bracketed text is never read, but scripts in Ch11, 13 and 14 contain fill-in blanks like [date] and [Names] that must be read, or "Week of [date]" becomes "Week of." | New narration rule: fill-in blanks are read; a slash inside them is read as "or". Only "[Narrator: …]" directions are silent. |
| Producer guide | Word counts. | Track table and total regenerated. |

## Fixes: AI-tells removed (sweep rule)

22 lines changed or cut across the Introduction, Afterword and Chapters 6–14. Types: summary lines that repeated the paragraph just before them (for example Ch6 "A full calendar is not evidence that you are needed…", Ch13 "A reason that was not on the list is not a reason…", Ch14 "Play the card only if…", Ch10 "Every official channel stayed technically open…", which also repeated the last line of Ch9); "Not X. It is Y." frames with nothing to carry (Afterword "That is not a flaw in the story…", Ch9 "That is not an attack…", Ch10 "It is not unwillingness."); stock tags ("There it is", "Nobody has to.", "a beat too late" twice, "Something in Sarah goes very still"); a decorative fragment run (Ch13 "Not softened, not slow-walked … Done.", Ch14 "Not feared. Not a beloved doormat."); one stacked "genuinely" ×3 (end of Ch7); "navigate" (Afterword).

Deliberately kept: "Not X. It is Y." where it corrects a belief the reader likely holds, which is the book's main argument move (for example Intro "That feeling is not a personality flaw"); the Ch2/Ch14 echo "Nobody has to remember to be the kind of person they already think they are"; the Ch13/Ch14 echo "checking for a catch that is not there"; the bookend "The dial was never about becoming harder"; and Calibration Checks and scripts, which were not touched.

## Notes (left as they are)

- Ch8 Script Four, the spoken private warning, is labelled Setting 3. It names Ryan's conduct, which Ch3 defines as Setting 4; the confirmation email afterward is what makes it Setting 3. Reads fine; change only if a careful listener complains.
- Ch5 "Ryan did a version of this in Chapter 3" under "the ask that arrives already promised": Ryan took work rather than promising Sarah's time. Close enough as "a version".
- "quietly" (49) and "genuinely" (40) are still frequent, about one each per chapter section. Not on the sweep list; trimming them would touch most pages.
- Cover: at thumbnail size the tick marks next to the "1" and "5" on the dial can read as "–1" and "5–". Cosmetic only.
- The project folder's copy of the cover JPG (`cover/audiobook-cover-2400.jpg`, 6 Dec) is an older export than the repo's, which has the 72 dpi header fix. Upload the repo copy.

## Still open for Dustin (unchanged from PR 10)

1. **Narrator name**: Tracks 01 and 19 still say "Narrated by [Narrator Name]". This is the one item that would embarrass a republish.
2. Pronunciations to confirm: Wazlawek, Phelan, Buehler, Brehm.
3. Export `production/companion.md` + `manuscript/references.md` as one PDF.
4. Republishing route and the copyright line (Q13).
5. Final listen.
