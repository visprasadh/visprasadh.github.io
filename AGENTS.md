# Agent context — visprasadh.site

Read this file first when picking up work on this repo.

## What this is

Personal portfolio site for **Vishnuprasadh Kumaravelu** — terminal-style single-page site. Originally forked from a monolithic HTML template; heavily customized for research, CV, blog, and bio content. Design credit on the About page.

**Owner:** Vishnuprasadh Kumaravelu — Joint PhD (AI) at IIT Hyderabad & Deakin University. Advisors: Dr. Srijith P K, Dr. Sunil Gupta. Focus: continual learning, machine unlearning, parameter efficiency.

## Architecture

- **One file:** `index.html` (~3.7k lines) — all HTML, CSS, and JS inline.
- **No build tools, no frameworks, no npm.** Serve as static files.
- **Do not modularize** into partials/CSS/JS splits unless explicitly asked — a prior split broke the site and was rolled back.

```
site/
├── index.html          # entire site
├── cv.pdf              # downloadable CV
├── AGENTS.md           # this file
├── assets/favicon.svg
├── fonts/              # Berkeley Mono Regular + Bold
└── articles/           # blog source — loaded at runtime via manifest.json
    ├── manifest.json   # list of *.md filenames (regenerate with scripts/build-blog-manifest.py)
    ├── crucible.md
    ├── the-hunt-for-red-october.md
    ├── karaikal-mango-festival.md
    ├── investigate-sleep-die-repeat.md
    ├── para-lora-rank-allocation.md
    ├── uncle-unlearning-continual-learning.md
    ├── evocl-evolving-domains.md
    └── drift-hawkes-event-modelling.md
```

**Local dev:** `python3 -m http.server 8080` then open `http://localhost:8080`

Blog posts require HTTP serving (not `file://`) so `fetch()` can load `articles/manifest.json` and each `.md` file.

## Layout (top → bottom)

1. **Nav bar** — `01._ABOUT` … `05._CV` (moved to header; was at bottom)
2. **Main output** — scrollable page content (`#main-output`)
3. **Command bar** — terminal input pinned to bottom (`#cmd-bar`, prompt host `vis`)

**Removed:** boot sequence on load, system header (KERNEL/AUTH/PID/UPTIME). Site opens directly on home page.

## Navigation (`PAGES` in JS)

| Nav label       | Page ID        | Content                          |
|-----------------|----------------|----------------------------------|
| `01._ABOUT`     | `page-home`    | Bio, ASCII HELLO art, contact badges |
| `02._RESEARCH`  | `page-work`    | Preprints + publications         |
| `03._BLOG`      | `page-about`   | Lumiere NITPY magazine articles  |
| `04._GALLERY`   | `page-matilda` | Placeholder / gallery stub       |
| `05._CV`        | `page-careers` | Full CV + PDF link               |

Page IDs retain old template names (`page-about` = blog, `page-careers` = CV, `page-matilda` = gallery).

## Design system

```css
--accent: #e8854a;   /* orange — was green (#00C47C) originally */
--fg: #8a9490;
--dim: #464e4a;
--bg: #0a0806;
--font: 'Berkeley Mono', monospace;
```

Terminal aesthetic: monospace, orange accents, dark background, scanline overlay. Class names like `.green` still exist in places but use `--accent`.

## Key UI behaviors

### Collapsible section headers
- Targets: `.resume-section-title`, `.section-header`
- **Collapsed by default:** only on `#page-careers` (CV)
- **Open by default:** Research (`// PREPRINTS`, `// PUBLICATIONS`) and elsewhere
- Toggle via click; `+` / `−` prefix on headers
- Implemented in `initCollapsibleSections()`

### Research page (`page-work`)
- Expandable `.project-row` → `.project-detail` on click
- Authors in `.pub-authors` inside `.project-detail` only (hidden when row collapsed)
- Highlight self: `<span class="pub-self">Vishnuprasadh Kumaravelu</span>`

### CV page (`page-careers`)
- Sections: Education, Publications, Projects, Accomplishments (collapsible)
- Faded text overridden to `--fg` via `#page-careers` scoped CSS (institutes, authors, descriptions)
- Scores/orange: `.resume-score`
- PDF button → `./cv.pdf`

### Blog page (`page-about`)
- Posts live in `articles/*.md` with YAML frontmatter — **single source of truth**
- On load, JS fetches `articles/manifest.json`, then each listed `.md` file
- Minimal inline markdown→HTML parser (headings, lists, links, bold, blockquotes, images)
- **Category:** inferred from frontmatter — `paper_url` → research; `medium_url`/`publication` → writing (override with `category:`)
- **Tag:** optional `tag:` in frontmatter; otherwise RESEARCH / POETRY / REVIEWS / CULTURE inferred from slug
- Feed cards, sidebar, hero strip, and article reader are rendered dynamically — no hardcoded article HTML in `index.html`
- Writing posts: `medium_url`, `image`, `publication` — **READ ON MEDIUM** badge
- Research posts: `paper_url`, `authors` — placeholder card art, **READ PAPER** badge
- Optional frontmatter: `description` or `dek` for card excerpt (defaults to first paragraph)
- Regenerate manifest after adding a file: `python3 scripts/build-blog-manifest.py`

### Terminal / easter eggs
- Full command system in `CMDS` object; `help`, `2am` lab mode, konami code, etc.
- Terminal easter eggs and template leftovers may still reference old company/product names unless cleaned up

## Publications (canonical list)

1. **PARA** — arXiv Apr 2026 — Post-Optimization Adaptive Rank Allocation for LoRA
2. **UnCLe** — arXiv Sep 2025 — An Unlearning Framework for Continual Learning
3. **EvoCL** — WACV 2025 — Continual Learning over Evolving Domains
4. **Drift-aware Neural Hawkes** — CODS-COMAD Dec 2024

Authors and links are in CV + Research sections of `index.html`.

## Blog articles

All eight posts are in `articles/` (four Lumiere NITPY writing pieces + four research summaries). See frontmatter in each file for URLs and metadata.

| File | Type | Link field |
|------|------|------------|
| `articles/crucible.md` | writing | `medium_url` |
| `articles/the-hunt-for-red-october.md` | writing | `medium_url` |
| `articles/karaikal-mango-festival.md` | writing | `medium_url` |
| `articles/investigate-sleep-die-repeat.md` | writing | `medium_url` |
| `articles/para-lora-rank-allocation.md` | research | `paper_url` |
| `articles/uncle-unlearning-continual-learning.md` | research | `paper_url` |
| `articles/evocl-evolving-domains.md` | research | `paper_url` |
| `articles/drift-hawkes-event-modelling.md` | research | `paper_url` |

## Editing guidelines

1. **Minimal scope** — match existing patterns; don’t refactor unrelated code.
2. **Prefer scoped CSS** (`#page-careers`, `#page-work`) over global changes.
3. **No commits** unless the user explicitly asks.
4. **No new markdown docs** unless requested (except this file).
5. HTML title/meta describe the portfolio owner; full rebrand of template strings is optional.

## Common tasks

| Task | Where to edit |
|------|----------------|
| Change bio / contact | `#page-home` in `index.html` |
| Add paper | `#page-work` + `#page-careers` |
| Add blog post | `articles/new-post.md` + run `python3 scripts/build-blog-manifest.py` |
| CV PDF | replace `cv.pdf` |
| Nav labels | `PAGES` array in JS |
| Colors | `:root` CSS variables |

## Contact links (used on About + CV)

- Email: visprasadh.k@gmail.com
- LinkedIn, GitHub, Scholar, X/Twitter, IIT Hyderabad, Deakin — see `#page-home` badges
