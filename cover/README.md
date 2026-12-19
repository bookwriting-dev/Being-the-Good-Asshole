# Cover files

| File | Use |
|---|---|
| `audiobook-cover-2400.jpg` | **Upload this one** to ACX / Audible and Author's Republic. 2400 x 2400 px, sRGB, 72 dpi, under 4 MB. |
| `audiobook-cover-2400.png` | Lossless copy of the same image. |
| `audiobook-cover-2400.svg` | Editable source. The Oswald font is embedded, so it renders the same anywhere. |
| `cover.svg` | The original 1600 x 2560 ebook-shaped design this was adapted from. Kept unchanged. |
| `fonts/` | Oswald (SIL Open Font License 1.1, licence text in `fonts/OFL.txt`). Free for commercial covers. |

To re-render after editing the SVG, open it in any browser or run it through Playwright or Inkscape at 2400 x 2400.

## Text on the cover

Everything below must match the store metadata and the spoken credits exactly.

- **Title:** The Good As\*hole's Playbook. D1 was decided by Dustin on 6 Dec 2026 to use the asterisk. The narrator says the full word.
- **Subtitle:** Scripts and Strategies for Workplace Survival
- **Author:** Dustin J. Kearney (changed from "D. J. Kearney" by Dustin on 19 Dec 2026). The same form is used in the credits, the copyright lines, the Introduction, the Afterword and the Acknowledgments.
- **Narrator:** Narrated by Chase Johner (added 19 Dec 2026). The same words are spoken in the opening and closing credits.

## Upload checklist

- The cover is square, at least 2400 x 2400, RGB, JPG or PNG. It has no borders, no web addresses, no prices, and no "audiobook" or "unabridged" wording.
- The title, subtitle, author and narrator on the cover match the metadata.
- The credits tracks (01 and 19) say the same title, author and narrator.
- The companion PDF (`production/companion.md` followed by `manuscript/references.md`, exported together as one PDF) is uploaded as the supplementary PDF.
- Author's Republic wants a plain filename: letters and numbers only, no spaces or special characters. Rename a copy before uploading, for example `GoodAssholesPlaybook2400.jpg`.
- Keep the lower-right corner clear of key text; some stores overlay a badge there. The current design already does.
- The JPG declares 72 dpi in its header (fixed in the final sanity check; it used to declare no unit).

## Store metadata

Enter these exactly, on ACX/Audible and on Author's Republic.

| Field | Value |
|---|---|
| Title | The Good As\*hole's Playbook |
| Subtitle | Scripts and Strategies for Workplace Survival |
| Author | Dustin J. Kearney |
| Narrator | Chase Johner |
| Companion PDF | `production/companion.md` followed by `manuscript/references.md`, as one PDF |
