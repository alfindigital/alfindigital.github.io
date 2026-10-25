# alfindigital.github.io

Personal developer profile for Alfin, served on GitHub Pages at https://alfin.is-a.dev (also reachable as https://alfindigital.github.io, which redirects).

**Status:** live. Static site, no framework, no runtime build. `index.html` is generated from a template (see below) and committed.

## What is on the page

- A hero, then a product showcase with screenshots of live sites (`assets/`).
- An indexed list of public repositories, with filter tabs.
- GitHub numbers (repositories, contributions, followers, languages) loaded live in the visitor's browser from `api.github.com` and `github-contributions-api.jogruber.de`. If a request fails, the page shows a placeholder or an error message instead of invented numbers.
- A small task-parsing demo, a command menu (`Ctrl K`), and light/dark themes.

## Files

| Path | Purpose |
|---|---|
| `index.html` | The page. **Generated** by `tools/build.py`; do not hand-edit if you can regenerate. |
| `style.css`, `tokens.css`, `app.js` | Styles, design tokens, behaviour. Edit these directly. |
| `assets/` | Product screenshots used by the showcase. |
| `tools/build.py`, `tools/index.tpl.html`, `tools/icons.json` | Generator, page template, cached Phosphor icons. |
| `_config.yml` | Keeps `tools/`, `README.md` and `DESIGN.md` out of the published site. |
| `CNAME` | Custom domain `alfin.is-a.dev`. **Must stay**: deleting it takes the domain down. |
| `DESIGN.md` | Design direction and rules the page follows. |
| `LICENSE` | MIT. |

## Run locally

```bash
python -m http.server 8000
# open http://127.0.0.1:8000
```

The page needs no build step to view; the server is only a convenience.

## Change the content

The project list, the showcase products and their descriptions live at the top of `tools/build.py` (`REPOS`, `SHOTS`). The page structure is `tools/index.tpl.html`.

```bash
python tools/build.py          # regenerate index.html
python tools/build.py --check  # exit 1 if index.html is out of date (changes nothing)
```

- Python 3 only, no packages.
- Icons are cached in `tools/icons.json`. Only an icon name that is not in the cache is fetched from `api.iconify.design`, so an unchanged build needs no network. To add an icon, add its name to `ICONS` and use `ic("<name>")` in the template.
- Only link a project as `Live` after you have checked that the URL answers.
- Changes to `style.css`, `tokens.css` or `app.js` do not need the generator.

## Deploy

Push to `main`: GitHub Pages builds and publishes automatically (branch `main`, root). Then check `https://alfin.is-a.dev` returns 200.

To change the DNS record of `alfin.is-a.dev`, open a pull request to [`is-a-dev/register`](https://github.com/is-a-dev/register) (`domains/alfin.json`). The domain must stay software-development related and non-commercial.
