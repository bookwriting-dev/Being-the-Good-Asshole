# The Good As*hole's Playbook

*Scripts and Strategies for Workplace Survival* by D. J. Kearney.

This repository holds the book's source files and the review and revision work on it.

## Layout

| Folder | What's in it |
|---|---|
| `manuscript/chapters/` | **The working text.** One Markdown file per audio track (`01-opening-credits.md` … `19-closing-credits.md`). All revisions happen here. |
| `manuscript/story-bible.md` | Canonical timeline, people, ownership and exact quotes for the Sarah storyline. Wins over the chapters when they disagree. |
| `manuscript/framework.md` | Canonical definitions of the dial, the three questions, the ladder and the Calibration Check format. |
| `manuscript/audiobook-manuscript-v1.txt` | The original studio manuscript as uploaded (PDF text extraction). Kept unchanged as the baseline. |
| `manuscript/references.md` | Source notes by chapter. Forms the notes section of the companion PDF. |
| `production/producer-guide.md` | Producer and narrator guide, pronunciation glossary, retail sample, track timings (not narrated). |
| `production/companion.md` | Source for the companion PDF: framework card, worksheets, script library. |
| `cover/` | Cover art. **`audiobook-cover-2400.jpg` is the file to upload** (2400 x 2400). `cover/README.md` has the cover text, store metadata and upload checklist. `cover.svg` is the original ebook-shaped design. |
| `review/` | Editorial review, the approved revision plan, the sanity-check plan and report, and the second sanity-check report. |
| `tools/` | `split_manuscript.py`, which produced `manuscript/chapters/` from the v1 text. |

**About the chapter files.** The PDF extraction lost paragraph breaks and subheadings, so `tools/split_manuscript.py` rebuilt them. It also restored the 34 hyphens the PDF stored as control characters (e.g. "color-coded") and removed page headers. A word-level comparison against v1 shows no narrated words lost or changed. Paragraphing is reconstructed, so if an editable original (Word or Google Doc) exists, it should replace these files.

## Workflow

1. Review the full manuscript and agree on a prioritized revision plan (`review/`).
2. Revise chapters only after the plan is approved, one pull request per batch, so each change is reviewable.
