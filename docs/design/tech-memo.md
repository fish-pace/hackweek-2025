# NOAA Technical Memorandum: Fish-PACE Hackweek proceedings

Plan and decisions for turning the hackweek material into a NOAA Tech Memo
(workshop proceedings). Started 2026-12-17. The draft lives in `tech-memo/`.

## Decisions (Eli, 2026-12-17)

- **Series: NMFS-F/SPO** (Scientific Publications Office). F/SPO is for Office
  of Science and Technology authors or topics national in scope; Ryan
  Vandermeulen is the NMFS Satellite Coordinator in the Office of Science and
  Technology.
- **Editors** are the six citation authors, in `CITATION.cff` order: Holmes,
  Vandermeulen, Wilson, Hyde, McKibben, Richardson. Hospital, Robinson and Peake
  are not editors (see `agent/handoff.md`).
- **Toolchain:** draft in Quarto under `tech-memo/`, render to `.docx` with a
  reference document and a bibliography. SPO takes Word files for editing and
  final submission; final polishing (section breaks, page numbering, the
  accessible PDF) happens in Word.
- **Project abstracts:** drafted by the agent from each project's repo README,
  slides and video; the teams check them before submission (Eli contacts them).

## Decisions (Eli, 2026-12-18)

- **Host line:** "Hosted by NOAA Fisheries" (not NASA as well).
- **Front matter:** the SPO tech memo team adds the cover, seal and emblem,
  leadership page, recommended citation and disclaimer. The draft has only a
  plain title page (title, host, dates, editors), then contents, acronyms,
  acknowledgments and the executive summary.
- **Working title** accepted: *Proceedings of the Fish-PACE Hackweek: Using NASA
  PACE Hyperspectral Ocean Color Data for Fisheries and Ocean Ecosystem
  Applications*.
- **Eli's name** in the memo: Elizabeth Eli Holmes.
- **Acronyms:** MOANA = Multi-Ordination ANAlysis; SPEXone = Spectro-polarimeter
  for Planetary Exploration one.
- **The tutorials go in the memo as condensed chapters**, not one-paragraph
  descriptions. They are content Eli and Ryan wrote, and the most reusable part
  of the hackweek. Each chapter: the notebook's explanatory prose, lightly
  edited; key code excerpts; 1–3 figures from the saved notebook outputs; the
  authors; a link to the full notebook. Roughly 4–8 pages each.
- **Which tutorials:** the 7 presented notebook tutorials plus the 4
  supplemental ones (below). JupyterHub orientation and Git/GitHub stay as short
  descriptions in the computing-environment section. Notebooks in the repo but
  not on the website (`earthdata_search`, `shapefiles`, `spexone`, `BRT_2D`)
  are left out.

| Tutorial | Notebook (fish-pace/2025-tutorials) | Authors |
|---|---|---|
| Accessing PACE data via earthaccess | `pace_earthdata_access.ipynb` | Holmes |
| Remote sensing reflectance (Rrs) | `vizualization_rrs.ipynb` | Vandermeulen |
| Data matchups | `matchups.ipynb` | Vandermeulen, Holmes |
| Accessing and visualizing MOANA data | `vizualization_moana.ipynb` | Vandermeulen, Holmes |
| Optical water classification and clustering | `water_classification.ipynb` | Vandermeulen |
| Light attenuation with Kd | `kd_vizualization.ipynb` | Vandermeulen |
| PACE, Bio-Argo and machine learning | `BRT_Argo_CHLA.ipynb` | Holmes |
| Bio-Argo data (supplemental) | `argopy.ipynb` | Holmes |
| Bio-Argo matchups to PACE (supplemental) | `argo-matchups.ipynb` | Holmes |
| OOI mooring data (supplemental) | `ooi.ipynb` | Holmes |
| Simple machine learning: CNN (supplemental) | `CNN_2D.ipynb` | Holmes |

Authors are as stated in each notebook's header. The notebooks have their
outputs saved, so figures can be taken from them without rerunning.

## What SPO requires

Sources: [Editing and Style Guidelines for the NOAA Technical
Memorandum](https://spo.nmfs.noaa.gov/sites/default/files/TechMemoGuidelines.pdf)
(dated Dec 2024) and the [Front Matter Template and Formatting
Notes](https://spo.nmfs.noaa.gov/sites/default/files/TMFrontMatterTemplateFormattingNotes.docx),
both linked from <https://spo.nmfs.noaa.gov/tech-memos>.

- **Workshop proceedings outline** (suggested, not mandatory): cover, title
  page, title verso, contents, acknowledgements (optional), executive summary,
  introduction (objectives, structure of the report, background), outcomes /
  observations / challenges, recommendations, concluding remarks (optional),
  keynote abstracts (optional, with keywords), literature cited, Appendix A
  participants (no personal photos), Appendix B agenda, Appendix C glossary.
- **Abstract**, if included, summarizes the workshop's objectives and
  recommendations.
- **Front matter** follows the SPO template, lower-case roman page numbers:
  title page (i, number not printed), citation and availability (ii), contents
  (iii), lists of figures and tables (optional), acronyms, acknowledgments,
  executive summary. The introduction starts on page 1.
- **Headings:** short; each heading has at least two subheadings or none; no
  stacked headings (two headings with no text between).
- **Readability:** spell out every acronym at first use; scientific names in
  full at first mention; italics only for journal titles, scientific names and
  vessel names.
- **Style:** GPO Style Manual; CSE Manual (8th ed.); serial comma; serif body
  font recommended. Citations follow Fishery Bulletin style (alphabetical by
  senior author, co-authors as initials + surname, DOI as `https://doi.org/…`;
  only published works in Literature Cited, web pages as footnotes).
- **Color** is discouraged; allowed for gradations on maps. Online color must
  survive conversion to grayscale.
- **Process:** (1) clearance in the Research Publication Tracking System (RPTS)
  is completed first; (2) send the Word file to the OST communications
  specialist for a technical edit, stating audience, return date and level of
  edit; (3) after edits, submit the Word file plus NOAA form 25-700 or a
  screenshot of RPTS approval to SPO, which assigns the number; (4) the author
  supplies a Section 508-compliant PDF. **A draft containing "TBD" or
  placeholders is returned unread**, so every draft note must be gone first.

## Reference examples

- NMFS-F/SPO-256 (May 2025), *Proceedings of the Third National Protected
  Species Assessment Workshop* — Eli's example. Training sessions are listed one
  per paragraph (date, instructor, description); keynotes have bio + summary;
  talks are numbered abstracts with numbered affiliations; appendices are the
  steering committee and agenda. <https://doi.org/10.25923/9jmw-3h10>
- NMFS-F/SPO-268 (Oct 2026), *Proceedings of the 15th National Stock Assessment
  Workshop* — newest proceedings; current leadership on the title verso
  (Lutnick; Neil Jacobs; Eugenio Piñeiro Soler — 268 misspells it "Solar").
  Conclusions and recommendations are in the executive summary; abstracts in an
  appendix. Citation form: "U.S. Dep. Commer., NOAA Tech. Memo. NMFS-F/SPO-###,
  ## p." <https://doi.org/10.25923/mhk1-dt32>
- NMFS-F/SPO-265, *Continuity of Satellite Net Primary Productivity Data* —
  related satellite topic; possibly worth citing.

## Outline

Front matter (unnumbered headings, roman pages): plain title page (SPO adds
cover, leadership page and citation); contents; acronyms; acknowledgments;
executive summary (with key outcomes and recommendations).

Body:

1. Introduction — background (PACE, hyperspectral ocean color, why fisheries),
   objectives, format (virtual, East and West cohorts, shared JupyterHub,
   participants), structure of the report.
2. Science lectures — summary, then one summary per lecture (speaker,
   affiliation). Six lectures; this replaces "keynote abstracts".
3. Coding tutorials — summary; computing environment (JupyterHub, Colab,
   earthaccess, Git and GitHub, with the orientation and Git sessions described
   briefly); then 11 condensed tutorial chapters (see the table above), each a
   second-level heading so it shows in the contents. This is the largest
   section of the memo.
4. Hackweek projects — how projects formed (brainstorm, pitch, teams,
   check-ins, final presentations), then 13 project abstracts with team members.
5. Outcomes, observations, and challenges.
6. Recommendations.
7. Concluding remarks.

Literature Cited. Appendix A organizing committee, lecturers and mentors;
Appendix B participants; Appendix C agenda; Appendix D glossary.

Abstracts go in the body (as in SPO-256), not an appendix (as in SPO-268),
because the projects are the hackweek's main output.

## Work chunks

0. Decisions, outline, skeleton that renders (this note; `tech-memo/`).
   **Done 2026-12-17.**
1. Source inventory — table of every source per section; flag gaps.
   **Done 2026-12-18: `docs/design/tech-memo-sources.md`.**
2. Appendices C and D — agenda from `book/schedule.yaml`, glossary from
   `book/reference/glossary.md`. Mechanical; exercises the pipeline.
3. Tutorial chapters — in three batches: (a) Ryan's four (Rrs, MOANA, water
   classification, Kd); (b) earthaccess, matchups, BRT/Bio-Argo; (c) the four
   supplemental ones. First a small script that pulls the PNG outputs out of
   the notebooks into `tech-memo/figures/`. Chapters go to Eli and Ryan to
   check.
4. Lecture summaries (slides, recordings).
5. Project abstracts — 13 × ~250 words, in 2–3 batches. Thin sources:
   `hab-prediction-west` (94-word README) and `oil-spills` (160 words, no
   slides) need slides or video.
6. Executive summary, abstract, introduction — written after 3–5.
7. Outcomes, challenges, recommendations — wrap-up slides, check-ins, Eli.
8. Figures — 2–3 for the front sections, plus a check of all tutorial figures:
   alt text on each, and readable in grayscale (maps with color gradations are
   allowed; colored line plots such as spectra may need line styles or a
   grayscale-safe palette, and the Managing Editor decides).
9. Production — literature cited, style pass, Word section breaks and roman
   page numbers, accessibility check, RPTS, technical edit, SPO.

## Needed from Eli (not in the repo)

- Applicant and participant numbers and their origins (agencies, universities,
  countries, career stage).
- Participant list with affiliations, and permission to list names
  (Appendix B); team members' affiliations for the abstracts.
- Post-event survey results, if any.
- Funding and acknowledgments (2i2c hub, NASA, CoastWatch, …).
- The hackweek's objectives as originally stated.
- Recommendations for future events.
- Status of three repos not on the projects list:
  `2026-proj-harmful-algae`, `2026-proj-pace-pnw-edna-phytoplankton`,
  `2026-proj-hab-predict`.
- ORCIDs for McKibben and Richardson.

## Toolchain notes

- `tech-memo/scripts/make_reference_docx.py` builds `reference.docx` from
  pandoc's default: Times New Roman body, Cambria headings (as in SPO-256 and
  SPO-268), all text black, plus the custom styles the draft uses.
- The title page is written by hand in the `.qmd` rather than from Quarto
  title metadata, so the contents list can sit after it; the contents
  is a raw Word TOC field that Word fills in when it opens the file (answer
  "Yes" to update fields).
- Gaps in the draft are marked with `::: {custom-style="Draft Note"}`. Before
  RPTS, `grep -rn "Draft Note" tech-memo/` must find nothing outside the
  reference-doc script.
- Roman/arabic page numbering needs Word section breaks; left to chunk 9.
- Citation style: `fishery-bulletin.csl` from the CSL styles repository, which
  matches SPO's examples more closely than the CJFAS style that NOAA's `asar`
  package uses.
- Checked 2026-12-17 against SPO's own example: the modified CSL gives
  "Somerton, D. A., K. Williams, and M. D. Campbell. 2017. … 115:343–354.
  https://doi.org/10.7755/FB.115.3.5." — identical except for the final period
  after the DOI, which SPO omits. Fix in chunk 9 if the editor cares.
- No LibreOffice on the hub, so the .docx has been checked only by reading it
  back with pandoc (styles applied, TOC field present, citation resolved), not
  by opening it in Word.
