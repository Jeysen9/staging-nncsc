# What is needed for an exact website copy

The public text and image URLs identify content and page names, but cannot reveal the full original implementation. For a **pixel-accurate, functional reproduction**, the following authorized materials are needed.

## Best option — official project export

Ask the site's administrator for:

1. The complete **WordPress site backup / staging export**, including `wp-content/themes`, necessary `wp-content/plugins`, and `wp-content/uploads` files.
2. A sanitized database export that has **no private registration, contact or account data** unless strictly authorised and needed.
3. The active theme and page builder name, versions and any license constraints.
4. A list of active forms, form fields and integrations, with test endpoints or non-production credentials where applicable.
5. Fonts, official NNCSC logo (SVG/PNG) and approved photos.

If they cannot share source files, you can provide a **browser-saved complete page** for each route instead:

- In Chrome or Edge, open each page.
- Press **Ctrl + S**.
- In Save as type choose **Webpage, Complete** (not HTML Only).
- This produces one `.html` file and a companion `_files` folder containing CSS, JS, images and fonts that the browser could load. Keep both together.
- Repeat for the homepage, alternate homepage, overview, competition teams, rules, register, stakeholders and contact pages.
- Put each pair in its own folder and ZIP them. Do not include browser cookies, passwords, authentication tokens, unpublished pages or private visitor data.
- For visual fidelity, also capture **full-page screenshots** of desktop (around 1440px width) and mobile (around 390px width). In Chrome DevTools, Ctrl+Shift+P → **Capture full size screenshot**.

A browser save can include **downloaded frontend assets only**, not the site's database, server-side PHP or form integrations. Some dynamic behavior may be absent and must be reimplemented separately.

## Known limits of this ZIP

- The original site resembles WordPress (public `/wp-content/uploads/` paths), but actual theme, PHP templates and plugins are not confirmed.
- Site imagery uses remote references because full downloadable originals were not obtainable in the build environment.
- Recreated CSS, structure and responsive behavior are approximations, not copies of the original code.
- Original form option values were not fully exposed in the public text view; current choices are placeholders.
- Both staging forms are purposely non-submitting.
- The source content may change; verify current details before staging approval.

## Why Netlify staging may differ

Netlify hosts this static replica directly. A functioning WordPress site needs WordPress/PHP hosting, a database, and a correctly configured staging instance. Converting public-facing WordPress pages to static HTML **does not bring along the WordPress admin panel or server-side functions**.
