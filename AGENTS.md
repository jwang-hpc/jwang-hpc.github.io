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
(index.html). The lab home has no visible
heading (its h1 is visually hidden); it opens with the mission, then the prospective-student note.
The Publications page lists every paper, including workshops and arXiv preprints without a published
version. News carries only peer-reviewed conference and journal papers,
not short papers. The owner chose not to list the Ph.D. thesis in Publications.
Selected papers are the owner's picks, marked "selected" in publications.json, and may include a workshop paper. Projects
are hidden for now: set "show_projects" to true in content/site.json to bring back the
tab and its pages. Tabs always open pages, never sections of a page. The lab home
shows the latest five news items ("home_news" in content/site.json) and links to news.html,
which lists them all by year and is not a tab. assets/js/site.js redirects the old in-page links (such as index.html#papers).

Both introductions are justified with hyphenation, except on phones. A group photo beside the lab mission
is set by "photo" in content/lab.json (a landscape file under assets/images/); leave it empty
for full-width text, and never use stock or generated people.

Preserve the single reading column. The homepage opens with
the portrait, with the name (the h1, at 30px), headline, then Email, Phone and Office lines as plain text (Scholar is hidden by "show_scholar" in profile.json)
beside it (no CV link), then the biography at full width, then Experience, Education, Grants and Service
from content/profile.json, taken from the owner's CV (no dollar amounts, talks or student committees); it has no News and no list of research areas. The Team page
(h1 visually hidden) opens with Principal Investigator, in the same format
as the students and with the homepage's contact lines (profile_lines) but no Google Scholar or Chinese name, then PhD Students and Alumni, two per row, photo beside text. Each student
lists, in order: name, term joined, representative work (publication ids in "representative",
shown as tags such as [Cluster'26]), topic, then schools only, as
"M.S. School" and "B.S. School"; empty fields are left out. Alumni use the same lines after
their role in the lab. Topics are hidden for now by "show_student_topics" in content/site.json. Courses on the Teaching page show a title and one line (code, school, every term); descriptions stay in the data, hidden by "show_course_descriptions". The lab mark stands in for a missing photo. Personal details on both pages use the body line height (line_height in content/design.json). Text styles each have one job: gray for secondary facts, bold for
everything in color except authors, news dates, venue tags and entry names, italic for a title inside a sentence, underline for links, and the "key" color in
content/design.json for venues, funders and lab members, not research terms in the introductions. Mark venues and funders in
news with "keywords" in news.json; Only UNC Charlotte and its departments link to their official sites, in the green "school" color without an underline; the names and
addresses are in content/institutions.json. Other schools, and every school on the Teaching page and in the homepage's CV sections, stay plain text. Lab members' names are colored from people.json in author lists only, not in news. Do not put text in tinted or bordered boxes
(chips, callouts, cards); use type, spacing and thin rules. Do not restore redundant PI links or the removed tagline.

The palette in content/design.json is black and white, with greys and a neutral dark
mode; do not reintroduce a green or gold theme. Links are marked by a thin underline. Besides
photos and sponsor logos, the only colors are the brick-red "key" and the green "school" links. Keep all text at least at body size. All text,
headings and navigation use locally hosted Roboto, so every visitor sees the same face:
18px regular (400) body text and navigation, Light (300) page and section headings, and
bold (700) entry names. The Chinese
name 王金震 uses 行楷 with its local subset; preserve font licenses. Other local
fonts remain in use by the design settings and typography preview page.
The header logo is black in light mode and white in dark.
The footer reads "© <year> Jinzhen Wang"; the year comes from "updated" in profile.json.
Every page uses assets/images/logos/hpdi-favicon.svg, black in light mode and near-white in dark.
Sponsor logos retain proportions, with equal 240×96px boxes in three columns.
Preserve mobile layouts, theme controls, keyboard access, and plain portraits on the Team page (no profile pop-ups).

## Workflow and Git

There is no local editor; the owner works through Claude Code sessions. Edit
content/*.json and source files directly, build and test, then commit and push
to local-design. Never merge or push main, force-push, or discard work; the owner
merges local-design into main to deploy through .github/workflows/pages.yml.
After pushing, confirm receipt by fetching and checking commit ancestry, not only
Git exit status. stamp-updated.yml stamps the update date on local-design pushes
(a bot commit follows yours); it must never write main.

Design settings live in content/design.json (validated by design.py, which also
generates the design tokens). Styling changes go in assets/css/.

assets/ has one folder per kind: css/, js/, fonts/, images/ (logos/, people/, slides/), cv/ and papers/.
Keep the PDF addresses in cv/ and papers/ stable, because other sites may link to them. Original photos stay in
assets/images/originals/ on the owner's computer: .gitignore covers it and the build skips it; never force-add them.
The cropped slideshow pictures and the team portraits are published. The CV is in the repository but no page links to it. Paper PDFs go in assets/papers/<id>.pdf.
The rotating pictures at the top of the lab home are listed in content/slides.json, in order, as
{"image": "file.jpg", "alt": "What the picture shows"}; the files go in assets/images/slides/ (2000 x 1000 px,
metadata-stripped JPEG). Other shapes are cropped to 2:1 around the center. An empty or missing list hides the slideshow.
At the owner's request, photos (slideshow, portraits, Team) cannot be dragged, selected or saved from the
right-click or long-press menu; assets/js/site.js and assets/css/design.css hold the rule. It only discourages saving.

## Citations and Google Scholar

Use verified publisher DOI metadata for citations, or a pasted Scholar/IEEE/ACM
BibTeX export. Do not fabricate pages, DOI, year or conference metadata. DeepCQ
currently cites its verified arXiv preprint until publisher metadata is available.

.github/workflows/scholar-sync.yml (every four months) uses Google Scholar only to
discover candidates. It adds a paper only with a confident Crossref match that
lists Jinzhen Wang, and opens a PR into local-design for the owner to approve;
unverified papers are reported for manual entry. Titles to skip go in
.github/scholar-ignore.txt.
