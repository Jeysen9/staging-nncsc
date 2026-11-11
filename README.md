# NNCSC Public Website — Rebuild for Staging

This is a structured **static, front-end-only reconstruction** of the publicly accessible Namibia National Cybersecurity Competition site (https://nncsc.net/), assembled for an internship staging exercise.

**Important accuracy notice:** This is **not** an extraction of the original WordPress source files, database, theme, or plugins. It aims to match the known **page structure, sections, navigation and general blue cyber-event styling**. Some text is summarized, graphics are approximated, external WordPress images are referenced, and detailed spacing/animations cannot be verified from public text extraction. It is **not pixel-identical** to the live website. No private code or protected backend was copied.

## Quick start (Windows / VS Code)

1. Extract the ZIP and open `NNCSC_Public_Website_Rebuild` in VS Code.
2. To view the site immediately, open a terminal in the project folder and run:
   ```powershell
   py -m http.server 5500 --directory dist
   ```
3. Open `http://localhost:5500/` in your browser.
4. If you edit `src/pages/*.html`, `src/layout/*.html`, or files in `public/assets`, rebuild with:
   ```powershell
   py build.py
   ```
5. Refresh the browser. The compiled site lives in `dist/`.

If `py` does not exist, use `python` instead. No npm packages are needed.

## Folder structure

```
NNCSC_Public_Website_Rebuild/
├── README.md                         # This guide
├── build.py                          # Generates deployable HTML using Python stdlib
├── tools_generate_people.py          # Recreates the stakeholders template when needed
├── src/
│   ├── layout/
│   │   ├── header.html               # Shared navigation
│   │   └── footer.html               # Shared footer and demo contact form
│   └── pages/                       # Individually editable page content
│       ├── home.html
│       ├── home-2.html
│       ├── nncsc-overview.html
│       ├── competition-teams.html
│       ├── competition-rules.html
│       ├── register.html
│       ├── team-members.html
│       └── contact-us.html
├── public/assets/
│   ├── css/site.css                   # Responsive appearance
│   ├── js/site.js                     # Dropdowns, timeline, form UI
│   └── images/                        # Fallback visuals and generic emblem
├── dist/                              # READY-TO-DEPLOY static site
│   ├── index.html
│   ├── home-2/index.html
│   ├── nncsc-overview/index.html
│   ├── competition-teams/index.html
│   ├── competition-rules/index.html
│   ├── register/index.html
│   ├── team-members/index.html
│   ├── contact-us/index.html
│   └── assets/...
└── docs/
    ├── PAGE_MAP.md
    ├── LIMITATIONS_AND_SOURCE_FILES.md
    └── QA_CHECKLIST.md
```

## Deployment to Netlify

- **Direct upload:** drag the **`dist` folder** to Netlify's manual deploy interface.
- **Git-linked deploy:** set build command `python build.py` and publish directory `dist`. If Python is unavailable in your Netlify build runtime, commit the `dist` directory and leave build command empty.
- Use a separate staging subdomain and **do not connect production forms** without permission.

## Safe demo functionality

Working: page navigation, desktop dropdowns, mobile menu, interactive theme timeline, form required-field validation, email input validation, conditional “Other” fields, responsive page layouts.

Not included: WordPress administration, live event registration submissions, email delivery, contact form backend, database, analytics, original theme plugins, CAPTCHA or private event systems. The forms explicitly **do not send or store** user details.

## Images

- The decorative network SVG and emblem in this repo are **locally drawn placeholders**, not official source assets.
- Some original publicly accessible images (sponsor logos, portraits, `hp1.png`) are linked to the live WordPress uploads directory using absolute HTTPS URLs. They show while online, but are not included in this ZIP, because full original assets were not available to download into the working environment. A fallback image is included for broken image requests.
- For a truly independent/offline snapshot, request a copy of the authorised site's `wp-content/uploads` assets and replace those URLs with local `assets/images/...` references.

## Editorial safety

The site reproduces some published headings, titles and factual details but uses condensed descriptions. Competition rules are summarized; the link to the current official rules is provided. Contact details are copied as published and must be independently verified before launch. Do not present this as the official NNCSC website or deploy publicly without permission.

See `docs/LIMITATIONS_AND_SOURCE_FILES.md` for exactly what to request to achieve an accurate reproduction.
