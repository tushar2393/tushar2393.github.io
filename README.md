# tushar2393.github.io

Static personal site for Tushar Khandelwal. Plain HTML/CSS/vanilla JS, no framework, no database.

## Edit content
All content lives in **content.json**. Edit it, then rebuild:

```
python3 build.py
```

That regenerates every page, sitemap.xml, robots.txt, and the RSS feed from the same file.

## Deploy
```
git add -A && git commit -m "content update" && git push
```
GitHub Pages builds automatically from the gh-pages branch. No other step needed.

## Filling in placeholders
Search for `[PLACEHOLDER:` across content.json. Each renders visibly on the site (highlighted) so nothing is missed. Key ones:
- Booking link (Cal.com/Calendly) — powers every "Book a call" button
- Headshot: replace `assets/img/headshot.jpg` with a real 4:5 photo
- Logo SVGs in index.html (text wordmarks are used as placeholders)
- Case visuals: screenshots/diagrams/short loops (MP4/WebM under 1.5MB, poster image, lazy-loaded)
- resume.pdf at the repo root, then set `site.resume_pdf` to `/resume.pdf`
- Testimonials: set `testimonials.enabled` to `true` once at least 2 real quotes exist (the section stays hidden until then)
- Analytics domain (see below)

## Analytics
Privacy-friendly, cookieless Plausible. After pointing a domain (or using tushar2393.github.io), set `site.analytics_domain` in content.json. CTA clicks (Book a call, Email me, LinkedIn) are recorded as `CTA Click` events. Cold-email visits are distinguishable by referrer and by appending `?ref=coldemail-<campaign>` or UTMs to the links you send.

## Custom domain
1. Set `site.url` and `site.analytics_domain` in content.json, rebuild.
2. Rename `CNAME.example` to `CNAME` containing your domain.
3. Add the DNS records GitHub shows in repo Settings → Pages.

## Notes
- Fonts are self-hosted WOFF2 subsets in assets/fonts (Fraunces, Inter, IBM Plex Mono).
- Dark theme is default; light theme follows the OS or the toggle, stored in localStorage.
- Works with JavaScript disabled: all content renders, theme follows the OS.
