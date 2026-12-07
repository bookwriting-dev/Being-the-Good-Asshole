# Final Sanity Check Plan (before republishing)

*Status: proposed, 7 Dec 2026. Waiting for Dustin's approval. Nothing below has been run yet.*

The six-phase revision (PRs 1 to 8) and the line-by-line prose check (PR 9) are merged. This is one last full pass over everything that ships, to catch anything those passes introduced or missed, before the files go to a narrator and then to ACX / Audible and Author's Republic.

This pass **checks**. It does not rewrite. Its only job is to find problems and fix the ones that are clearly wrong. Anything that is a matter of taste or changes the book's meaning comes back to Dustin as a question.

## What ships, and so what gets checked

| Deliverable | Source in the repo | Who uses it |
|---|---|---|
| 19 narrated tracks | `manuscript/chapters/01` to `19` | Narrator, listeners |
| Producer and narrator guide | `production/producer-guide.md` | Narrator, producer |
| Companion PDF | `production/companion.md` (exported to PDF) | Listeners |
| Notes and references | `manuscript/references.md` (inside the companion) | Listeners |
| Audiobook cover | `cover/audiobook-cover-2400.jpg` | ACX, Author's Republic |
| Store metadata | title, subtitle, author, narrator, description | ACX, Author's Republic |

`manuscript/story-bible.md` and `manuscript/framework.md` are the yardsticks the check measures against. They are not shipped.

## How each finding is graded

| Grade | Meaning | What happens |
|---|---|---|
| **Blocker** | Would get the upload rejected, misstate a fact or a name, or break the book's own rules (canon, framework). | Fixed in this pass. Republishing waits for it. |
| **Fix** | A clear error a listener could notice: a typo, a broken cross-reference, a script that differs between the chapter and the PDF. | Fixed in this pass. |
| **Query** | A judgment call, or a change to meaning or voice. | Listed for Dustin with a recommendation. Not changed until he answers. |
| **Note** | Cosmetic or optional. | Listed only. |

**The whole check passes** when there are zero open Blockers and zero open Fixes, every Query has an answer from Dustin, and Dustin's own items (the last section) are done.

## The checks, in order

The order runs from automated and broad to manual and narrow, so the mechanical errors are cleared before anyone reads closely. Each step lists what is checked, how, and what counts as a pass.

### Step 1. Automated sweep of the text (scripts, whole repo)

Small throwaway scripts run over all 19 tracks, the companion and the producer guide. Their results go in the report; the scripts themselves are not added to the repo unless they prove worth keeping.

| # | Check | Pass when |
|---|---|---|
| 1.1 | **Word counts and timings.** Recount every track and compare with the producer guide's track list (now 78,492 words, about 8 h 26 min). | Every track's count matches the table, and the total matches. |
| 1.2 | **Title spelling.** Every written title says "As\*hole's", and every credits stage direction tells the narrator to say "Asshole's". No stray "Asshole" or "A**hole" in the printed title anywhere. | Zero mismatches in chapters, companion, guide, README files, cover SVG text. |
| 1.3 | **Author name.** "D. J. Kearney" everywhere, with that spacing. | Zero variants ("D.J.", "DJ", "Dustin"). |
| 1.4 | **House style from PR 9.** Straight quotes or apostrophes, missing Oxford commas in lists, UK spellings ("recognise", "colour", "cancelled"), "one on one" without hyphens, "broken record" vs "broken-record technique". | Zero hits, or each hit listed with a reason to keep it. |
| 1.5 | **Print-only leftovers.** Markdown that a narrator would trip on (tables, `*`, `#`, bullets), "see page", "above / below", "figure", "table", URLs, "close the cover", "turn the page", "this book" where "this audiobook" is meant. | Zero hits in narrated text, apart from the track markers and bracketed credits directions. |
| 1.6 | **Repeated and doubled words.** "the the", doubled sentences, paragraphs that appear twice (a known risk from the PDF rebuild and the cuts). | Zero accidental repeats. Deliberate thesis-line repeats are kept. |
| 1.7 | **Numbers for the ear.** Numerals the narrator could read two ways ("1/3", "Q3", "$124k", "10x", years like "Y1"). | Each one either reads naturally or is covered by the producer guide. |
| 1.8 | **Calibration Check format.** All ~89 checks match the framework §5 pattern: "Setting n, Rung n. Dial up, Setting n: … Dial down, Setting n: …", each under about 60 words, rationale outside the check. | Every check parses, and every setting and rung is in range (1 to 5, 1 to 4). |
| 1.9 | **Canonical lines.** Each line in story-bible §2 (Nadia's line, Ryan's post, "Reliable." and so on) appears word for word wherever it is quoted. | Every quotation matches the bible exactly. |
| 1.10 | **Every story-bible and framework [FIX] is applied.** Each [FIX] and C1 to C13 is searched for its old wording and its new wording. | Old wording is gone and new wording is present for every item. |

### Step 2. Canon and continuity (reading, Sarah's storyline)

One read of the Sarah storyline across all chapters, with the story bible open.

- **Timeline:** every month, weekday, year marker (Y0 to Y3) and "X weeks later" agrees with story-bible §3, and nothing happens out of order.
- **People:** names, roles, pronouns and who-knows-what agree with story-bible §1. Sarah has no team (C1).
- **Ownership:** tracker, reporting workstream, exceptions queue, vendor refresh, cross-team proposal follow story-bible §4.
- **Money:** every salary and offer figure ($112k, $124k, about $130k and the rest) agrees between Ch12, Ch13, Ch14 and the companion's Building the Number worksheet.
- **Cross-references:** every "in Chapter n", "back in Chapter n", "n chapters back" and "you'll see in Chapter n" points to the right chapter and describes what is actually there after the cuts.
- **The Ch8 Ryan escalation (D4)** and the Ch9 "the Monday after" opening read as one continuous story.

**Pass when:** zero contradictions with the bible, and every cross-reference lands.

### Step 3. Framework consistency (reading, every script)

- Every script's Calibration Check matches the framework rules in §1 to §4: writing alone does not raise the setting, Setting 3 means a contested decision put on the record, Setting 5 means formal process or external leverage, non-dispute moves sit at Rung 1, and rung skips happen only for safety, legality or evidence at risk.
- Offer leverage stays Setting 5, and the Ch12 competing-offer script is labelled Setting 5 (Dustin's decision).
- The three-questions scoring in Ch3 worked examples obeys the framework §3 table.
- Ch3 states the dial and the ladder as two separate scales, and the rung names are the new ones.

**Pass when:** every check's labels can be defended from the framework text, with no exceptions.

### Step 4. Companion PDF matches the audio (side by side)

- Every script in the companion's script library is word for word the same as in its chapter, including its Calibration Check. (PR 9 changed chapter wording; this is where drift is most likely.)
- Every worksheet matches the exercise it comes from: the same steps, the same names, the same numbers.
- The framework card matches `framework.md`.
- Nothing in the companion refers to a script or exercise that was cut. Nothing in the audio promises the PDF something that is not in it.
- The notes in `references.md` cover every study, statistic and named researcher the audio cites, and nothing the audio no longer cites.

**Pass when:** a diff of every script and worksheet against its chapter shows no differences, and the cross-check of citations shows no gaps either way.

### Step 5. Facts and references (spot check, not a full re-check)

Phase 3 fact-checked the book in full. This step re-checks only what has changed since then (Phase 4 cuts, Phase 5 audio frames, PR 9 wording) plus a sample.

- Every number, date, study finding and attribution in a sentence that changed since Phase 3 is checked again against its source in `references.md`.
- A random sample of 10 claims from unchanged text is re-checked as a control. If the sample finds any error, the step widens to the whole book.
- Legal, HR and pay statements (pay transparency, at-will employment, references, recording calls) still hold as of December 2026, checked by web search, because those laws change.

**Pass when:** every changed claim and every sampled claim is supported by its source, and no legal statement is out of date.

### Step 6. Narrator readiness (reading aloud, at narration pace)

- A read-through of every track as the narrator would read it, using the producer guide's rules. The aim is to catch what the eye misses: tongue-twisters, sentences too long for one breath, unclear quotation boundaries (who is speaking), and headings the narrator cannot voice cleanly.
- Every name, term and number in the text either is in the pronunciation glossary or is obvious.
- Every frame the guide describes (Corporate Translation, Exercise, Sidebar, Calibration Check, Spoken Script) appears in the text in the form the guide says.
- Picks a **retail sample** of 1 to 5 minutes with no explicit language in its first lines, and writes it into the producer guide.

**Pass when:** no sentence needs a second take to make sense, the glossary is complete, and a retail sample is chosen.

### Step 7. Cover, credits and store metadata (one table)

- The cover image is re-checked against the ACX and Author's Republic requirements **as they stand on the day** (looked up fresh, since the rules change): square, at least 2400 × 2400, RGB, under the size limit, no borders, web addresses, prices or "audiobook" wording.
- The title, subtitle and author on the cover, in track 01, in track 19, in the producer guide, in the companion title and in the planned store metadata are compared in one table. They must be letter for letter the same.
- Copyright lines in track 19 say the right year and holder.
- The cover is viewed at full size and at thumbnail size (about 200 px) to confirm the title is readable on a phone.

**Pass when:** the table has no differences, and the cover meets every current requirement.

### Step 8. Repo housekeeping

- README files describe the current state (for example, the main README still calls `cover.svg` "the current cover", which is now `audiobook-cover-2400.jpg`; it should also mention `production/companion.md`, `manuscript/references.md` and the cover README).
- Every remaining "[FIX]" marker in the story bible and framework is either applied (and can be marked done) or listed as a Query.
- `review/revision-plan.md` shows all phases done.

**Pass when:** a newcomer reading the README finds the right file for each job on the first try.

## How the results come back

1. All findings go in one report, `review/sanity-check-report.md`, grouped by step, each with its grade, file and line, and the fix made or the question asked.
2. Fixes go into one pull request, one commit per step, so each kind of change can be reviewed on its own. `companion.md` is updated in the same commit as any chapter change it mirrors.
3. After the fixes, steps 1.1 and 1.8 run again, so word counts, timings and every Calibration Check are re-verified on the final text.
4. Queries come to Dustin in the project thread, all at once, each with a recommended answer.

Rough size: steps 1, 7 and 8 are quick. Steps 2, 3, 4 and 6 each mean a full read of the book, so this is a multi-session job of about the same size as the PR 9 prose check.

## What's left for Dustin

These need Dustin and cannot be done in the repo. The check can run without them, but the book cannot be republished without them.

| # | Item | Where it lands |
|---|---|---|
| D-a | **Narrator's name.** Replace "[Narrator Name]" in tracks 01 and 19, and enter the same name on ACX. | `01-opening-credits.md`, `19-closing-credits.md` |
| D-b | **Pronunciations to confirm:** Wazlawek, Phelan, Buehler. Ideally from each researcher's own recorded talks or department page. | Producer guide glossary |
| D-c | **Export `companion.md` to PDF** and upload it as the ACX supplementary PDF. Best done after this check, so the PDF has the final text. | ACX upload |
| D-d | **Answer the Queries** from the report. | Report |
| D-e | **Republishing route.** Confirm whether this replaces the existing title on ACX / Author's Republic or goes up as a new edition, since that decides what the stores need (new audio, new cover, new description). | Store setup |
| D-f | **Final listen.** Once audio exists, listen to the first and last minute of every track and the whole retail sample against the text. This is the only check of the recording itself. | After narration |
