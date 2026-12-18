# Handoff

Rolling session state for agents. Orientation, not a task list.

## Repo state (2026-12-17)

- The hackweek ran 26–30 January 2026 (virtual). Since then the repo has had only
  post-event edits to `book/projects/list_of_projects.md` (links, contributor
  names); last commit 2026-02-23.
- Agent docs (`AGENTS.md`, `CLAUDE.md`, `agent/`, `docs/design/`) added on branch
  `agent-docs`.

## Things noticed, not acted on

- Event dates: Eli confirmed 26–30 January 2026 are correct (the book had a stale
  "Oct 20 to 24, 2025"; fixed in `book/_config.yml` and the time-zone link in
  `book/logistics.md`). The book title is still "Fish-PACE Hackweek 2025",
  matching the repo name; left as is.
- README's "New or updated tutorials" section is marked out of date; tutorials now
  come from `fish-pace/2025-tutorials` at build time (see `AGENTS.md`).

## Citation authors

The real organizers, per Eli: Holmes, Vandermeulen, Wilson, Hyde, McKibben,
Richardson (in that order in `CITATION.cff`). The `team/` files tag more people
"Organizer team" (Hospital, Robinson, Peake) — those labels are not the author
list. Dale Robinson was a helper; Jon Peake possibly a helper; Sunny Hospital was in
the end neither organizer nor helper. None of them go on the citation. Missing: ORCIDs for McKibben and Richardson; McKibben may use initials
"S. M." (GitHub `smmckibben`), unconfirmed.

## Tech memo (started 2026-12-17, branch `tech-memo`)

Turning the hackweek into a NOAA Tech Memo (proceedings, NMFS-F/SPO). Plan,
decisions, SPO rules and the chunk list are in `docs/design/tech-memo.md`; the
Quarto draft is `tech-memo/`. Chunks 0 (decisions, skeleton that renders to .docx)
and 1 (source inventory, `docs/design/tech-memo-sources.md`) are done. Drive
slides cannot be downloaded by an agent; captions need a tool or Eli. Gaps that
need Eli are listed in both notes.

## Design notes

- `docs/design/tech-memo.md` — tech memo plan, SPO requirements, toolchain.
- `docs/design/tech-memo-sources.md` — where each memo section's material is, and gaps.
