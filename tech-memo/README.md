# Fish-PACE Hackweek NOAA Technical Memorandum (draft)

Draft of the hackweek proceedings as a NOAA Technical Memorandum, NMFS-F/SPO
series. Plan, decisions and SPO requirements: `docs/design/tech-memo.md`.

## Build

```bash
cd tech-memo
python scripts/make_reference_docx.py   # only if the styles change
quarto render                            # -> _output/fish-pace-tech-memo.docx
```

Open the `.docx` in Word and update fields to fill the table of contents.

## Layout

- `fish-pace-tech-memo.qmd` — main file; includes `sections/*.qmd` in order.
- `sections/00-front-matter.qmd` — cover, title page, citation page, contents,
  acronyms, acknowledgments (SPO front matter template order).
- `reference.docx` — Word styles (built by `scripts/make_reference_docx.py`).
- `references.bib`, `fishery-bulletin.csl` — bibliography; the CSL is modified
  to match SPO's citation examples (see the note at its top).
- `images/` — the Commerce seal and NOAA emblem from SPO's front matter
  template.

Gaps are marked with Word style **Draft Note**. SPO returns any draft with
placeholders, so `grep -rn 'Draft Note' sections/` must be empty before RPTS.
