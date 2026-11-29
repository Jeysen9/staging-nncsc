# NNCSC website

The eight site pages use NNCSC copy retrieved on 29 November 2026. The nine gallery routes are generated from one edition catalogue. The site runs as static HTML and has no runtime dependencies. Contact and registration forms validate locally.

## Where to edit

| Change | Source |
| --- | --- |
| Page wording or section order | `src/pages/` |
| Header, navigation and footer | `src/layout/` |
| Homepage cover and skills section | `src/components/cover.html`, `skills.html` |
| Timeline and gallery markup | `src/components/archive.py` |
| Year, theme, photo filename, caption, credit or source URL | `src/content/editions.json` |
| Archived photographs | `public/assets/images/gallery/<year>/` |
| Official shield, portraits and partner logos | `public/assets/images/official/` |
| Fonts, shared controls and navigation | `public/assets/fonts/`, `public/assets/css/base.css` |
| Layout and responsive rules | `public/assets/css/sections.css` |
| Animation styling and scroll triggers | `public/assets/css/motion.css`, `public/assets/js/motion.js` |
| Year selection and photograph viewer | `public/assets/js/timeline.js`, `gallery.js` |

To add a year, insert an edition in the catalogue and put its WebP files in the corresponding year folder. The build creates its timeline tab, panel and gallery page. Each photograph includes an accessible description, credit and source.

## Preview on Windows

Open the project in VS Code. If Python 3 is installed, run these commands in PowerShell.

```powershell
python build.py
python tests/check_structure.py
python tests/content_checks.py
python tests/security_checks.py
python -m http.server 5500 --directory dist
```

Open http://localhost:5500. With Node.js installed, the prebuilt site can also be served with `npx --yes serve dist --listen 5500`. Edit the source files and rebuild to regenerate `dist/`.
