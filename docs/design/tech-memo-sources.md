# Tech memo: source inventory

Chunk 1 of `docs/design/tech-memo.md`. Where the material for each section of
the memo comes from, whether an agent can reach it, and what is missing.
Checked 2026-12-18.

## What an agent can and cannot reach

| Source | Reachable? | Notes |
|---|---|---|
| This repo (`book/`, `team/`, `cookiecutter.yaml`) | yes | Schedule, lecture and tutorial tables, project list, glossary, event description, sponsors |
| `fish-pace/2025-tutorials` | yes (public) | 11 tutorial notebooks with outputs saved; last commit 2026-08-04; **no LICENSE file** |
| 16 `fish-pace` project repos | yes (public) | All MIT-licensed; READMEs vary from complete to the unfilled template (below) |
| 28 YouTube recordings | yes, public (oEmbed check) | All on Eli's channel (EEHolmes-DataScience). Captions not fetched: no caption tool is installed on the hub |
| Slides on Google Drive (lectures, tutorials, 11 projects) | **no** | Drive answers "the owner hasn't given you permission to download this file" for every deck, Google Slides and PDFs alike |
| Application form responses, Slack, check-in notes, any survey | **no** | Not public; needed for participants, outcomes and recommendations |

### Two asks that unblock most of the writing

1. **Slides:** download the shared Drive folder
   (<https://drive.google.com/drive/folders/1nqhyqtgOFSr_dIR-nd8L8wndSTSbiYzV>)
   and the project slide decks, as a zip, onto the hub **outside the repo**
   (for example `~/fish-pace-sources/`). They are other people's slides, so
   they are not committed here; the memo cites the recordings and repos.
2. **Captions** for the 28 recordings, either (a) downloaded by Eli from
   YouTube Studio (it is her channel), or (b) fetched by the agent with
   `yt-dlp` (PyPI `yt-dlp`, widely used, actively maintained) installed in a
   throwaway venv in the scratchpad, not added to the repo. Captions matter
   most for the seven projects whose READMEs have no results (below) and for
   the lecture summaries.

## By section

### Front matter and introduction

| Need | Source | Status |
|---|---|---|
| Event description, format | `cookiecutter.yaml` `about:`; `book/logistics.md`; `book/preliminary/index.md`; `book/projects/index.md`, `project_roadmap.md` | have |
| Background on PACE and fisheries uses | Werdell et al. 2019 (in `tech-memo/references.bib`); PACE Mission lecture recording; hyper-fish-book <https://ocean-satellite-tools.github.io/hyper-fish-book/>; <https://pace.oceansciences.org/applications.htm> | have |
| Objectives as stated | Not written down anywhere in the repo beyond the `about:` text | **ask Eli** |
| Applicant and participant numbers, origins, career stage | Application form (closed; link commented out in `cookiecutter.yaml`) | **ask Eli** |
| Acknowledgments | Sponsors in `cookiecutter.yaml`: NASA GSFC PACE, NOAA Fisheries, NOAA CoastWatch, Openscapes, OceanHackWeek, NANOOS, 2i2c; UW eScience hackweek template | have list; **Eli to confirm wording and funding** |

### Science lectures (5)

| Lecture | Speaker | Recording | Slides |
|---|---|---|---|
| The PACE Mission | Jeremy Werdell | <https://youtu.be/MnvZcQ4PiKc> | Drive (blocked) |
| Hyperspectral Products for Fisheries Applications | Ryan Vandermeulen | **none** | Google Slides (blocked) |
| Harmful Algal Blooms and Hyperspectral Ocean Color Data | Shelly Tomlinson, Sachi Mishra | <https://youtu.be/FAw9YW8TMno> | Drive (blocked) |
| Phytoplankton Community Composition from Ocean Color | Sasha Kramer | <https://youtu.be/AiRPInRGgfM> | Drive (blocked) |
| Optical Light Fields and Fish Behavior | Christopher Haak | <https://youtu.be/rsnLtDM4AdM> | **link points to the shared folder, not a file** (`book/presentations/lectures.md`, `light-view`) |

The Hyperspectral Products lecture has slides but no recording, so its summary
depends on the slides or on Ryan. Welcome (<https://youtu.be/rUI7ECz5huY>) and
wrap-up (<https://youtu.be/lLN83LdV7nM>) recordings feed the introduction and
the outcomes section.

### Coding tutorials (11 chapters + 2 short descriptions)

Notebooks are in `fish-pace/2025-tutorials`; "figures" counts saved PNG outputs.

| Chapter | Notebook | Recording | Figures | Notes |
|---|---|---|---|---|
| earthaccess | `pace_earthdata_access.ipynb` | <https://youtu.be/dlLSfh1eXLY> | 4 | slides on Drive |
| Rrs | `vizualization_rrs.ipynb` | <https://youtu.be/PpWlTDGvXA8> | 6 | cites 10.1093/icesjms/fsx187 |
| Matchups | `matchups.ipynb` | <https://youtu.be/evirFjwotcQ> | 7 | 3 code cells not run |
| MOANA | `vizualization_moana.ipynb` | <https://youtu.be/9pH9j0qXtZA> | 7 | cites 4 DOIs |
| Water classification | `water_classification.ipynb` | <https://youtu.be/LzLeNGE-DCI> | 4 | cites 10.1016/j.rse.2022.113233 |
| Kd | `kd_vizualization.ipynb` | <https://youtu.be/nsdx1O1Q_ow> | 7 | |
| BRT and Bio-Argo | `BRT_Argo_CHLA.ipynb` | <https://youtu.be/G_B8hRPIlbY> | 6 | talk slides: <https://fish-pace.github.io/chla-z/text_and_talks/chla_depth_talk_2.html> |
| Bio-Argo data (suppl.) | `argopy.ipynb` | none | 3 | 7 code cells not run |
| Argo matchups (suppl.) | `argo-matchups.ipynb` | none | 3 | |
| OOI mooring (suppl.) | `ooi.ipynb` | none | 2 | 2 code cells not run |
| CNN (suppl.) | `CNN_2D.ipynb` | none | 9 | **1 error output**, 6 code cells not run |
| JupyterHub orientation (short) | — | <https://youtu.be/-5q8ogDpH-A> | — | slides on Google Slides (blocked) |
| Git and GitHub (short) | `book/preliminary/git.md` | <https://youtu.be/MxrktCV2k_c> | — | slides on Google Slides (blocked) |

DOIs cited in the MOANA notebook: 10.1016/j.rse.2015.07.004,
10.1111/fog.12487, 10.1364/AO.50.004535, 10.1364/OE.398127.

**Versioning.** The notebooks changed after the hackweek (last commit
2026-08-04). The memo should link to a fixed version: tag a release of
`2025-tutorials` and, ideally, mint a Zenodo DOI so Literature Cited can cite
it. The repo also has no LICENSE; both are Eli's call, in that repo.

### Projects (13 listed)

"Results" = the README has a non-empty results/findings section. Slides are
all on Drive (blocked); videos are public.

| Project | README words | Results in README | Slides | Video title (differs from listed title?) |
|---|---|---|---|---|
| water-quality | 1,780 | yes | yes | "The use of remote sensing for water quality dynamics in the Northern G[ulf]…" |
| fishdrum | 499 | yes | yes | "Red Drum habitat: Fish distribution and investigation into environment…" |
| blue-monday | 275 | no | yes | "BLUE carbon Mapping Of the Niger Delta Across the Years" |
| hypoxia-zones | 460 | no | yes | "Hypoxia in the Gulf Coast" |
| trawling4PACE | 244 | no | yes; also `final_notebooks/trawling4PACE.pptx` in repo | "Improving predictions of silver hake fishing hotspots using PACE hyper…" |
| megafauna | 876 | yes | yes | "A comparison of whale species environmental niche occupation using PAC[E]…" |
| plankton-fish-guilds | 857 | yes | yes | "A glimpse of food webs from sPACE" |
| help-the-kelp | 514 | yes | yes | "Assessing California kelp forests using PACE" |
| bloom-bloom-bloom | 1,390 | yes | yes | "A comparison of hyperspectra across regions and phytoplankton groups…" |
| optical-bot | 214 | no (template README) | **none listed** | "Combining IFCB data with PACE to explore phytoplankton community struc[ture]" |
| oil-spills | 160 | no | **none listed** | "Detect and Track Oil Spills" |
| hab-prediction-west | 94 | no | yes | "Predicting Pseudo-nitzschia blooms in California" |
| ifcb-phytomix | 214 | no (template README) | yes | "Labeling PACE Data with Phytoplankton Community Composition Derived fr[om IFCB]…" |

Seven abstracts (blue-monday, hypoxia-zones, trawling4PACE, optical-bot,
oil-spills, hab-prediction-west, ifcb-phytomix) depend on slides or captions.
optical-bot and oil-spills have no slides, so for those the video is the only
account of results. Several video titles describe the work more narrowly than
the listed title (hab-prediction-west is about *Pseudo-nitzschia* in
California; blue-monday is about blue carbon); the abstract titles should match
what was done, and the teams can confirm.

Team members' affiliations are in none of these sources: **ask Eli**
(application data) or the teams.

#### Repos in the org but not on the projects list

| Repo | State | Guess |
|---|---|---|
| `2026-proj-harmful-algae` | Unfilled template README; 8 notebooks, 3 figure PDFs; 2 contributors; last commit 2026-01-30 | Started, not presented |
| `2026-proj-pace-pnw-edna-phytoplankton` | Real project description (PACE + eDNA phytoplankton community prediction); 10 notebooks; 6 contributors; last commit 2026-01-29 | A project that dissolved or merged before the final presentations |
| `2026-proj-hab-predict` | Unfilled template; 3 notebooks; 1 contributor; last commit 2026-01-27 | Superseded by `2026-proj-hab-prediction-west` |

**Ask Eli** whether any of these belong in the memo.

### Outcomes, recommendations, conclusions

| Need | Source | Status |
|---|---|---|
| Wrap-up content | Wrap-up recording <https://youtu.be/lLN83LdV7nM>; slides on Drive (blocked) | captions or slides needed |
| Daily check-ins (Rose, Bud, Thorn) | Not in the repo | **ask Eli** whether notes exist |
| Survey | Unknown | **ask Eli** |
| Recommendations | Eli and Ryan | **ask** |

### Appendices

| Appendix | Source | Status |
|---|---|---|
| A — organizers, lecturers, mentors | `CITATION.cff`, `team/*.yaml`, handoff (who is and is not an organizer); mentors named in `list_of_projects.md` (Peake, Wilson) and teams (Robinson, Tomlinson) | have; mentor list to confirm |
| B — participants | Application data | **ask Eli** (names, affiliations, permission) |
| C — agenda | `book/schedule.yaml` (times in Pacific) | have |
| D — glossary | `book/reference/glossary.md` (tools terms only) | have; ocean color terms to add |

## Literature Cited candidates

- Werdell et al. 2019, PACE mission overview (in `references.bib`).
- DOIs from the tutorials (above).
- Project READMEs' reference lists (water-quality, megafauna, plankton,
  kelp, bloom-bloom-bloom).
- The tutorials release (once tagged), the hackweek website, and the project
  repos, cited as software or web pages per SPO rules (web pages as
  footnotes).
- NMFS-F/SPO-265 (satellite net primary productivity), if relevant.

Raw downloads from this inventory (cloned repos) are in the session scratchpad
only and are not committed.
