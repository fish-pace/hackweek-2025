# Agent instructions

Instructions for coding agents (Claude Code, Antigravity, others) working in this
repo. **Edit `AGENTS.md`, not `CLAUDE.md`**: `CLAUDE.md` holds only the line
`@AGENTS.md` so Claude Code picks this file up.

Start with `agent/handoff.md` (current state, open threads). Design decisions and
their reasons are in `docs/design/`.

## What this repo is

The website for the Fish-PACE Hackweek (organized by NOAA Fisheries / NASA PACE,
hosted on the fish-pace GitHub org), published at
<https://fish-pace.github.io/hackweek-2025/>. It is two linked sites built from the
UW eScience hackweek template:

- **Splash page** — `cookiecutter.yaml` + `{{ cookiecutter.repo_directory }}/index.html`,
  rendered by cookiecutter. Team cards come from `team/*.yaml`; schedule from
  `book/schedule.yaml`.
- **Jupyter Book** (v1, `jupyter-book<2`) — `book/`, table of contents in
  `book/_toc.yml`, settings and MyST substitutions in `book/_config.yml`.

Tutorials are **not** stored here: at build time the workflows copy
`fish-pace/2025-tutorials` (main) into `book/presentations/notebooks`. Changes to
tutorial content belong in that repo. `book/presentations/hackweek/` holds a few
executed notebooks committed directly.

## Tech memo (in progress)

`tech-memo/` is a Quarto draft of the hackweek proceedings as a NOAA Technical
Memorandum (NMFS-F/SPO), rendered to Word. Plan, SPO requirements and work
chunks: `docs/design/tech-memo.md`; build steps: `tech-memo/README.md`. It is
not part of the website build.

## Building

- `scripts/build_resources.sh` does the full build (team yaml → cookiecutter json →
  splash page → `jupyter-book build book/`). Output in `book/_build/html`.
- Environment: `conda/environment.yml` (locked in `conda/*lock.yml`). For a quick
  check of book changes only, `jupyter-book build book/` is enough.
- CI: `deploy.yaml` publishes to GitHub Pages on push to `main`; `netlifypreview.yaml`
  builds a Netlify preview for PRs labelled **`preview`**; `qaqc.yaml` checks that
  notebooks have no outputs (`nb-clean`), runs codespell, and link-checks.
  `build_website.xyaml` is disabled on purpose (wrong extension).

## Conventions

- Work on a branch and open a PR; label it `preview` when the rendered site needs
  checking. Do not push to `main`.
- Committed notebooks must be output- and metadata-clean (CI enforces it).
- `.templatesyncignore` lists files that are event-specific and must not be
  overwritten by syncing from the upstream template.
- Project listings live in `book/projects/list_of_projects.md`; team-member files
  are `team/<order>-<first>-<last>.yaml` (order controls display order).
