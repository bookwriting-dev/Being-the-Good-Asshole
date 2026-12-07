# Final Sanity Check: Report

Run on 7 Dec 2026 against `main` after PR 9, following [`sanity-check-plan.md`](sanity-check-plan.md) (approved by Dustin the same day).

**Result: no Blockers.** 24 Fix items were found and applied in this PR. 14 Queries went to Dustin, who answered "All recommended" on 7 Dec 2026; they are applied in this PR too (see the end of this report). 14 Notes are recorded and left as they are.

Line numbers are as found, before the fixes. Track numbers map to chapters as in the producer guide (Track 03 = Chapter 1 … Track 16 = Chapter 14).

## Totals after the fixes

- **Words:** 78,201 after the Query answers, about 8 h 25 min at 155 wpm. The track table is regenerated with a written counting rule (see Step 1.1).
- **Calibration Checks:** 70 in the chapters, all parse in the fixed format.
- **Companion:** 290 of 290 script-library paragraphs match the chapters word for word.

## Step 1: Automated sweep

| # | Grade | Where | Finding | Action |
|---|---|---|---|---|
| 1.1 | Fix | producer-guide track table | Tracks 03–16 matched, but 02, 17 and 18 were each 1 off and 01 and 19 used an undocumented rule. | Regenerated with a stated rule (words with a letter or digit, excluding track markers and `[Narrator: ...]` directions). |
| 1.2 | Pass | all | Title spelled "As\*hole's" everywhere it is printed. In-text "asshole" in chapter prose is narrated body text, outside D1. | — |
| 1.3 | Pass | all | Author "D. J. Kearney" everywhere. | — |
| 1.4 | Fix | producer-guide:34 | "recognisable" | "recognizable" |
| 1.4 | Fix | Ch3:281 | "one on one" | "one-on-one" |
| 1.4 | Fix | Ch4:311, companion:231 | Double quotes nested in double quotes ("urgent"). | Inner quotes made single. |
| 1.5 | Fix | Ch8:45 | "See Merton, above." | "Remember Merton." |
| 1.5 | Fix | Ch14:291 | "the one you have read twice" | "heard twice" |
| 1.5 | Fix | Afterword:15 | "while you were reading" (the same Afterword says "hearing this now") | "while you were listening" |
| 1.5 | Query | Ch1:160, Ch3:13 | "Read that again." / "Read it again and notice..." | See Q1. |
| 1.5 | Note | Ch5:275, Ch6:149, Ch12:203, Ch14:99 | "the tools above", "all of the above" and similar. Natural in speech. | Left. |
| 1.5 | Note | Intro | "its limits are stated on the page"; "this book", "readers" throughout. Fine for the audiobook of a book. | Left. |
| 1.6 | Note | Ch9 Script Six, Ch10 Script Five | Near-identical template wording for the HR-ready summary and the formal-complaint framing. Deliberate echo; reads as a callback. | Left. |
| 1.7 | Pass | all | Money spelled out; times and acronyms standard. | — |
| 1.8 | Note | 10 checks | 61–79 words against the "about 60" guideline. Longest are Ch14:205 (79) and Ch14:221 (74). | Left; they read cleanly. |
| 1.8 | Note | Ch4:269, Ch7:181, Ch9:161 | Base labels with a qualifier ("delivered by behavior", "rising to Setting 4 at the third instance", "held in reserve"). | Left; readable. |
| 1.8 | Fix | Ch6:83, Ch6:187 | A stray "Setting 2, Rung 1." line right before a Calibration Check that says it again, so the narrator would read it twice. | Deleted (and in the companion). |
| 1.9 | Pass | all | Canonical lines (Ryan's post, Elena's line, "Reliable.", "I can look at it Monday.") exact. | — |
| 1.10 | Pass | story bible | Every [FIX] applied or its passage cut. | Status line added. |

## Steps 2–3: Canon, continuity and framework

| Grade | Where | Finding | Action |
|---|---|---|---|
| Fix | Ch9:113 | Said "the first two are spoken … the rest are written". Scripts Two, Three and Four are spoken; One, Five and Six are written. | Corrected (and in the companion). |
| Fix | Ch10:123 | Said "the first two are spoken". Only Script Five is written. | Corrected (and in the companion). |
| Fix | Ch11:215 | In late November the proposal is on *next* quarter's steering agenda (Ch10, Ch12), not "Q4". | "now on next quarter's steering agenda" (and in the companion). |
| Fix | Ch13:9 | December to March is three months, not four. | "three months after" |
| Query | Ch4:337, Ch5:383–385 | A spoken private line labelled Setting 3, which the framework reserves for a written record. | Q2 |
| Query | Ch4:359 | "I've got the forecast Thursday" six weeks after the Q3 forecast shipped. | Q3 |
| Query | Ch5:357 vs 419 | Script says "around four hours a week"; recap says "five or six". | Q4 |
| Query | Ch7:131 | A dial-up at Rung 2 that also sends a note to your manager (Rung 3). | Q5 |
| Query | Ch8:67 and section headings 8.4–8.6 | Headings are one rung ahead of what each section does, and L67 says rungs one and two happen at once. | Q6 |
| Query | Ch10:91 | "Wednesday, the same week as the cold open" reads as the same day as the cold open. | Q7 |
| Query | Ch10:219 | In October, "her November review is still missing". | Q8 |
| Query | Ch11:205 | Monthly update sent after Q4 starts says "Next: Q4 forecast build". | Q9 |
| Query | Ch11:261 | "six weeks in it", but the file starts after the late-November review and Ch12 opens two weeks after it. | Q10 |
| Query | Ch13:25, 121, 165, 171, 213 | The title-change loss was November Y0, two years before Ch13, but Ch13 calls it "last year" and Script Five says "second consecutive cycle". | Q11 |
| Query | Ch14:149 | Marcus has managed Sarah for about four years by Ch14, not "two". | Q12 |
| Note | Ch3:441 | "When Chapter 6 calls a decline Setting 2" – Ch6's single decline is Setting 1; the Setting 2 items are the recurring-meeting exit. | Left; the point still holds. |
| Note | Ch6:91, 169, 173 | "Q3 model" in July sits close to the spring "Q3 forecast". Reads as a different piece of work. | Left. |
| Note | Ch5:111 | "one hundred and eighty thousand" vs "a hundred and eighty" elsewhere. | Left; both natural. |
| Note | Ch9:91 | Queue resolves "two weeks later" (mid-October) vs bible "early October". | Left. |
| Note | Ch9:161 vs Ch10:163 | Dial-down of the reserve summary says "past Rung 2" in Ch9 and "past Rung 3" in Ch10. | Left; different situations. |
| Note | Ch10:211 | "the audit this book has run at the close of every Part so far" – Part 1 has none. | Left. |
| Note | Ch12:173 | "two weeks ago" is closer to three by the ask. | Left. |
| Note | Ch13:111 | "for most of a year" is about seven months. | Left. |
| Note | Ch4 | The prose versions of a few checks differ slightly from the script-section checks. | Left; the script-section ones are canonical. |

## Step 4: Companion vs audio

| Grade | Finding | Action |
|---|---|---|
| Fix | Nadia's spoken script and its check (Ch3) were missing from the companion's script library. | Added a "Chapter 3" section. |
| Fix | The producer guide and cover README described the PDF as companion.md alone; references.md says it forms the PDF's notes section. | Both now say: companion.md followed by references.md, as one PDF. |
| Pass | Script library matches the chapters word for word (290/290 paragraphs after the syncs above). | — |

## Step 5: Facts spot check

| Grade | Where | Finding | Action |
|---|---|---|---|
| Fix | Ch6:37 | Rogelberg did not run the survey himself; he reports a large-company (Verizon) survey. | "Steven Rogelberg reports a survey of more than thirteen hundred employees …" |
| Fix | references.md Ch4 | Becker, Belkin, Conroy & Tuskey is cited in the text but was missing. | Added (Journal of Management, online first 2019, doi:10.1177/0149206319890655). |
| Fix | references.md Ch10 | Allen et al. (2004) meta-analysis is cited in the text but was missing. | Added. |
| Pass | | Artz et al. (16% vs 20%), Becker (three studies, about 400 adults), Freedman & Fraser, Ames & Wazlawek, Judge, Housman & Minor, Babcock, Porath, EEOC filing deadlines. | — |

## Step 6: Narrator readiness

| Grade | Finding | Action |
|---|---|---|
| Fix | Glossary lacked five researchers named in the text. | Added Sophie Leroy (luh-ROY), Jack Brehm (BREM, confirm), Dennis Regan, Steven Rogelberg (ROH-gul-burg), Manuel Smith. |
| Fix | No retail sample chosen. | Track 03, Section 1.1, "The Tale of Two Employees" (about 520 words, 3.5 min, no explicit language). Written into the producer guide. |
| Pass | Every script line has its own paragraph after its label; all stage directions are in brackets and in the credits only. | — |

## Step 7: Cover, credits and metadata

| Grade | Finding | Action |
|---|---|---|
| Pass | Cover is 2400 × 2400 RGB JPG, 389 KB; text matches the credits exactly. | — |
| Fix | The JPG header declared density 72 with no unit. | Unit byte set to dots per inch (header only; image data untouched). |
| Fix | Author's Republic wants plain alphanumeric filenames. | Noted in cover README with an example name. |
| Fix | No single place listed the exact store metadata. | "Store metadata" table added to cover README. |
| Query | Track 19 copyright and audio-production lines say "© 2026 by D. J. Kearney". | Q13 |

## Step 8: Housekeeping

| Grade | Finding | Action |
|---|---|---|
| Fix | README layout table named `cover.svg` as the current cover and omitted the companion, references and review files. | Updated. |
| Fix | Status lines in revision-plan.md (D1 "open"), framework.md (relabels "will be applied") and story-bible.md were stale. | Updated. |

## Queries for Dustin

**Answered 7 Dec 2026: "All recommended."** Q1–Q3 and Q5–Q12 are applied as recommended (chapters and companion). Q4 and Q14 keep the text as it is, as recommended. Q13 keeps the credits as they are (© 2026, D. J. Kearney, for text and audio).

1. **"Read that again" (Ch1:160, Ch3:13).** A listener can't reread. Recommend "Let that land." in Ch1 and "Hear it again, and notice …" in Ch3.
2. **Spoken "Setting 3" (Ch4:337, Ch5:383–385).** Recommend making it written in both places: "a Setting 3 note … sent privately, once."
3. **"The forecast Thursday" (Ch4:359).** Recommend "the June forecast refresh" so it isn't heard as the Q3 forecast again. Leaving it is also fine.
4. **Hours (Ch5:357 vs 419).** The recap adds Owen's hour on top of the script's number, so both can stand. Recommend keeping both, or changing the recap to "Call it about five hours a week" to close the gap.
5. **Ch7:131 dial-up.** Recommend dropping "and send your manager a two-line note" so it stays Rung 2.
6. **Ch8 rungs.** Recommend retitling 8.4 "Rung One: Real-Time Reclamation", 8.5 "Rung Two: The Private Warning and the Paper Trail", 8.6 "Rung Three: The Repeat Offender", and rewording L67 to say a correction in the room is still Rung 1.
7. **Ch10:91 timing.** Recommend "The next morning, in a short conversation of its own rather than tacked onto a one-on-one."
8. **Ch10:219.** Recommend "her November review is on course to be missing".
9. **Ch11:205.** Recommend "Next: Q1 planning input" (and in the companion).
10. **Ch11:261.** Recommend "two weeks in it" and "at two weeks".
11. **Ch13 "last year" (the most noticeable).** Recommend: L25 "Two Novembers ago, he says. Before any of this."; L121 "what the room said the first time"; L165 "from the first one. The first time she had nothing …"; L171 "Twice now. The first time, undocumented …"; Script Five (L213 and companion) "the second cycle where promotion stalled: the first time without specific criteria …".
12. **Ch14:149.** Recommend "for four years".
13. **Copyright lines (Track 19).** Confirm the year (2026, or the original publication year for the text) and that D. J. Kearney is the right holder for both the text and the audio production (℗).
14. **Ch10 Script Four (sponsor ask)** is now described as spoken. If you picture it as an email, say so and I'll adjust the intro sentence.

Also still open for Dustin, from the plan, and not text changes: narrator name in the credits and store metadata; pronunciations of Wazlawek, Phelan, Buehler and now Brehm; and exporting companion.md + references.md as one PDF.
