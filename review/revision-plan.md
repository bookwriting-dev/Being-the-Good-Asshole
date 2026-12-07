# Revision Plan: *The Good As\*hole's Playbook*

Status: **approved by Dustin on 6 Dec 2026, as written.** The recommended answers to D2–D5 are adopted. D1 was decided on 6 Dec 2026: "As\*hole" with the asterisk in all printed text; the narrator says the full word. **All six phases are done** (PRs 2–9). The final pre-republish check is in [`sanity-check-plan.md`](sanity-check-plan.md) and [`sanity-check-report.md`](sanity-check-report.md). D5: no editable original has been provided, so the per-chapter Markdown files are the working text.
The findings behind each item are in [`editorial-review.md`](editorial-review.md); section numbers (S1–S10) refer to it.

## Guiding principles
1. Keep the thesis, the framework, the Sarah/Nadia/Scott structure, and the research honesty. This is a line-and-continuity revision, not a rebuild.
2. Fix things that are *wrong* before things that are *long*.
3. Revise in the repo, one pull request per batch, so every change is reviewable as a diff against `audiobook-manuscript-v1.txt`.
4. Produce one clean narration script and keep the producer guide in its own file.

## Phase 0: Decisions only Dustin can make (before any edits)
| # | Decision | Recommendation |
|---|---|---|
| D1 | Title spelling: "As\*hole's" or "Asshole's"? Cover, credits, metadata and narration must all match. | Pick one and use it everywhere. The narration will say the word either way, so the choice is about cover and storefront text. |
| D2 | Length target. | ~76–78k narrated words (about 8h15m), cut from meta-commentary, repetition and padded sentences rather than content. |
| D3 | Ch3: split into two chapters, or keep one chapter and add a spoken recap? | Keep one chapter and add a 60-second recap. That avoids renumbering every cross-reference. |
| D4 | Part 3: let one case escalate and cost Sarah something (S6), or keep the gentle outcomes and say so? | Let the Ch8 Ryan case go to rung 3 (a second incident and a manager escalation). It is a modest rewrite that gives "Offense" real stakes. |
| D5 | Source of truth: is there an editable original (Word, Google Doc, Markdown) behind the PDF? | Work from the original if one exists. Otherwise I'll convert this text to per-chapter Markdown files in `manuscript/chapters/`. |

## Phase 1: Foundations (no prose changes yet)
1. **Story bible** (`manuscript/story-bible.md`). This covers the timeline by month, everyone's role and reporting line, salaries, who owns the tracker, reporting workstream and exceptions queue, and Nadia's exact line. It resolves every item in S5.
2. **Framework spec** (`manuscript/framework.md`). It sets the five settings, the three questions and scoring, and the ladder (renamed to avoid the "documented pushback" collision, e.g. Private / Written / Witnessed / Formal). It also includes the rule from Ch14's preamble that the dial measures force, not stakes. Every Calibration Check gets audited against it.
3. **Split the files.** Move the producer guide, glossary and track table to `production/`. Keep the narrated text in `manuscript/`.

## Phase 2: Correctness (highest priority)
4. **Continuity fixes** from the story bible (S5). The main ones:
   - Scott's employer
   - "Sarah's team" and who owns reporting
   - the exceptions queue outcome
   - the notes she didn't take (Ch9)
   - the pre-arranged ally echo (Ch8)
   - Nadia's line quoted identically everywhere
   - the Feb/March offer and the reference-check timing (Ch14)
   - the years Sarah went without asking
   - one Yes Audit recount, in Ch14 as Ch1 promises
5. **Concept and fact fixes** (S9): Grant's selfless vs. otherish givers, Burris consistency, burnout 42/35, the Gallup paragraph, the misattributed chapters and Code rules, and the Granovetter citation.
6. **Unsourced absolutes.** Either source each one or soften it to an honestly flagged inference, in the same register the book already uses well.
7. **Ch1 composite framing.** Label Sarah and Scott's numbers as a composite parable where they first appear, and resolve "no second part" vs. "three behaviors."
8. **Internal contradictions** in methods: the Ch7 Script Seven clinical response, the Ch3 scoring examples, and the Ch11 monthly/fortnightly dial-down.
9. **Calibration Check audit.** Bring all ~80 checks into the framework spec, with a consistent spoken format that matches the producer guide.

## Phase 3: Fact-check pass
10. Verify every cited study against its source and fix numbers. The known open items are Buehler 99%, Ames 60/15, the Anderson sample, and Exley & Kessler's sample sizes.
11. **Build the references** (S8) as `manuscript/references.md`, to become a PDF companion with the citations, exercise worksheets and the full script library.

## Phase 4: Cut and line edit
12. **Remove self-grading meta-commentary** book-wide (S3), while keeping the inline research caveats.
13. **Remove duplicated material:** the second explanations of Baumeister and Burris, the reprinted HR summary, the repeated "one note on all five/six" boilerplate, the double Ch7 preview, and the Ch6 sidebar duplicate.
14. **Line-edit Ch7–14 for voice** (S2), back to the short, declarative rhythm of Ch1–6. Sentences over ~40 words get split or cut.
15. **Trim the long chapters,** with these targets:

    | Chapter | From (words) | To (words) |
    |---|---|---|
    | Ch3 | 7.7k | ~6.5k |
    | Ch5 | 7.0k | ~6k |
    | Ch10 | 7.5k | ~6k |
    | Ch12 | 7.5k | ~6.5k |
    | Ch14 | 7.5k | ~6.5k |
    | Ch9 | 6.0k | ~5.2k |

16. **Rein in superlatives** ("single most…", "most important in this book") so the few that remain mean something.
17. **Optional, pending D4:** escalate the Ch8 Ryan case.

## Phase 5: Audio adaptation
18. Convert the tables (invoice, Energy Ledger) and list debris into spoken prose.
19. Give each callout type one spoken frame: Corporate Translation, Exercise, sidebar, Spoken Script, Calibration Check. Remove the emoji and print-only references ("pages ago").
20. Audit pull quotes. Remove any that repeat the sentence just before them.
21. Expand the pronunciation glossary with the missing researchers and characters.
22. Recount words per track and update the title page and track table so they agree.

## Phase 6: Cover and distribution
23. Apply D1 to the cover.
24. Make a 2400×2400 square audiobook version with text converted to outlines or a flattened JPG (RGB, under 5 MB), keeping the lower-right corner clear.
25. Final pass: cover text must match the opening and closing credits exactly.

## Proposed order of pull requests
1. Story bible, framework spec, and file split (Phase 1).
2. Correctness fixes for Part 1 and Part 2 (Ch1–7).
3. Correctness fixes for Part 3, Part 4 and back matter (Ch8–14).
4. Fact-check and references.
5. Cut and line edit, one PR per Part.
6. Audio adaptation.
7. Cover.

Each PR is reviewable on its own, and nothing merges without your OK.
