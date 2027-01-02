# Website maintenance

This repository contains Jinzhen Wang's current academic website and HPDi Lab
at UNC Charlotte. Build only the current design; do not restore retired Classic
alternatives, Editorial, Simple or Compact demos, snapshot exports, or legacy pages.

## Source and verification

- Content is in content/*.json. build.py generates dist/, which is ignored.
- Use Python's standard library; preserve static hosting and accessibility.
- Run python3 build.py, python3 scripts/check_site.py and Python unittest discovery.
- Preview with the real build (python3 -m http.server -d dist). Exclude Git,
  credentials, generated output and local state from temporary preview sources.
- Never infer student or publication facts. Publication/project IDs stay stable.

## Design

The site is a set of separate pages sharing one header, modelled on a lab site: the
logo opens lab.html (mission, News, Selected Publications, Sponsors) and the tabs in
content/site.json are Publications, Teaching, Team (people.html) and Jinzhen Wang
(index.html). Selected papers are those marked "selected" in publications.json. Projects
are hidden for now: set "show_projects" to true in content/site.json to bring back the
tab and its pages. Tabs always open pages, never sections of a page. News appears on
the lab home only, where it scrolls and is not folded. assets/site.js redirects the old in-page links (such as index.html#papers).

Both introductions are justified with hyphenation, except on phones. A group photo beside the lab mission
is set by "photo" in content/lab.json (a landscape file under assets/); leave it empty
for full-width text, and never use stock or generated people.

Preserve the single reading column. The homepage opens with
the portrait, with the name (the h1, at 30px), title, department, university, email, office and Scholar as plain text
beside it (no CV link; the PDF stays in assets/cv/), then the biography at full width; it has no News. Team members are
listed two per row, photo beside text. Do not put text in tinted or bordered boxes
(chips, callouts, cards); use type, spacing and thin rules. Do not restore Education,
Professional Service, redundant PI links or the removed tagline.

The palette in content/design.json is black and white, with greys and a neutral dark
mode; do not reintroduce green or gold. Links are marked by a thin underline. Only
photos and sponsor logos carry color. Keep all text at least at body size. All text,
headings and navigation use Palatino, served as the locally hosted TeX Gyre Pagella
so every visitor sees the same face, with 18px body text. The Chinese
name 王金震 uses 行楷 with its local subset; preserve font licenses. Other local
fonts remain in use by the design settings and typography preview page.
The header logo is black in light mode and white in dark.
The footer reads "© <year> Jinzhen Wang"; the year comes from "updated" in profile.json.
Every page uses assets/hpdi-favicon.svg, black in light mode and near-white in dark.
Sponsor logos retain proportions, with equal 240×96px boxes in three columns.
Preserve mobile layouts, theme controls, keyboard access, and team/CV dialogs.

## Workflow and Git

There is no local editor; the owner works through Claude Code sessions. Edit
content/*.json and source files directly, build and test, then commit and push
to local-design. Never merge or push main, force-push, or discard work; the owner
merges local-design into main to deploy through .github/workflows/pages.yml.
After pushing, confirm receipt by fetching and checking commit ancestry, not only
Git exit status. stamp-updated.yml stamps the update date on local-design pushes
(a bot commit follows yours); it must never write main.

Design settings live in content/design.json (validated by design.py, which also
generates the design tokens). Styling changes go in assets/*.css.

The CV lives at assets/cv/jinzhen-wang.pdf, paper PDFs at assets/papers/<id>.pdf.
Gallery photos go in assets/gallery/ as metadata-stripped JPEGs, at most 2000 px.

## Citations and Google Scholar

Use verified publisher DOI metadata for citations, or a pasted Scholar/IEEE/ACM
BibTeX export. Do not fabricate pages, DOI, year or conference metadata. DeepCQ
currently cites its verified arXiv preprint until publisher metadata is available.

.github/workflows/scholar-sync.yml (every four months) uses Google Scholar only to
discover candidates. It adds a paper only with a confident Crossref match that
lists Jinzhen Wang, and opens a PR into local-design for the owner to approve;
unverified papers are reported for manual entry. Titles to skip go in
.github/scholar-ignore.txt.
