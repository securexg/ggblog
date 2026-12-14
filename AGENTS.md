# Inklog — Agent Instructions

This workspace is **Inklog**, a personal blog for dictated, visual-first stories (comparison tables, photography, clean typography).

## Project & Deployment Info
- **Local Path:** `/Users/gaurav/Documents/Webs/blog`
- **Live URL:** `https://inklog.pages.dev/`
- **GitHub Repo:** `https://github.com/securexg/ggblog` (`main` branch)
- **Cloudflare Account ID (`Simply Plugged`):** `7eb4c77c0d1e33504035e2c2403a0682`
- **Cloudflare Pages Project:** `inklog`

### Publish Workflow (Run After Every Edit)
```bash
cd /Users/gaurav/Documents/Webs/blog
git add -A
git commit -m "Publish: <short summary>"
git push origin main
CLOUDFLARE_ACCOUNT_ID=7eb4c77c0d1e33504035e2c2403a0682 wrangler pages deploy . --project-name=inklog --branch=main
```
After deploying, verify both `https://inklog.pages.dev/` and the new `/posts/<slug>` URL return `HTTP/2 200` with `curl -sI`.

## File Structure
- `index.html` — Blog home page with topic filters (`#filterGroup`), live client-side search (`#searchInput`), and post grid (`#postGrid`).
- `posts/<slug>.html` — Individual story pages (use `posts/keeping-a-simple-notebook.html` as the structural template).
- `style.css` — Shared design system and responsive layout.
- `favicon.svg` — Site favicon at root.
- `LINKEDIN_GUIDE.md` — Mandatory formatting, graphic, and GitHub Actions scheduling rules for all LinkedIn posts.

## Adding a New Article
When the user shares rough notes for a new story:
1. Create `posts/<slug>.html` matching `posts/keeping-a-simple-notebook.html` (includes Open Graph / Twitter Card `og:image` meta tags for automatic link previews, reading progress bar, `.article-header`, `.article-hero-img`, `.prose` body, `.wide-block` / `.table-wrap` for tables, `.inline-figure` for visuals, `.share-bar` with Copy link / WhatsApp / X / LinkedIn, and minimal footer with anonymous author box, copyright, and `/contact` link).
2. Keep all reader-facing copy natural and human. Never mention the author's personal name, direct email address, GitHub, Cloudflare, Cloudinary, HTML, or dictation/transcripts in public copy.
3. Add a new `<article class="post-card">` at the **top** of `#postGrid` in `index.html` with accurate `data-tag`, `data-title`, and `data-desc` attributes (lowercase) so search and filtering work.
4. If introducing a new category tag, add a matching `<button class="filter-btn" data-filter="<tag>">` inside `#filterGroup` in `index.html`.
5. Update the `"Latest"` nav link in `index.html` to point to the newest post.
6. Verify any external stock image URLs (e.g. Unsplash) return `HTTP 200` before deploying.

## Typography & Design Standards (Mandatory)
- **Fonts:**
  - Headings & Site Title: `Satoshi` (via Fontshare, with `-apple-system, BlinkMacSystemFont, sans-serif`)
  - Body, UI & Article Prose (`.prose`): `Inter` (via Google Fonts, `1.12rem`, `line-height: 1.68`)
  - Metadata / Dates / Tags: `JetBrains Mono`
- **Palette:** Canvas `#FAF9F6`, Surface `#FFFFFF`, Subtle `#F3F2EE`, Ink `#141413`, Muted `#4A4A48`, Border `#E5E4DF`, Accent `#0F766E`.
- **Copy & Article Writing Rules (Mandatory):**
  - **Preserve the author's voice & flow:** Keep the user's exact words, phrasing, and flow as-is. Do not over-trim or summarize away the author's points, examples, or nuances; keep every topic well-represented, only fixing grammar and punctuation unless the user explicitly asks to change the structure.
  - **Short paragraphs & bullet points:** Break content into short, scannable paragraphs and use plenty of bullet points.
  - **Depth, subtopics & elaboration:** Write long, detailed, impactful articles. Do not keep posts short or surface-level; elaborate thoroughly on every point, example, and nuance, organized into clear subtopics (`<h2>` and `<h3>` sections) with anchor IDs.
  - **Table of Contents at the top:** Include a clean, clickable Table of Contents near the top of every new article linking to each major subtopic so readers can scan and jump easily.
  - **Bold key terms:** Bold important words and key takeaways whenever focus is needed.
  - **Visuals & Gemini-created images:** Add as many helpful graphics, inline figures, and Gemini-generated images (saved under `images/<slug>/`) as needed to illustrate the story. Always compress and optimize every image (e.g., `sips -Z 1200 -s formatOptions 70`) so `hero.jpg` stays under **300KB** for fast loading and WhatsApp/social link previews.
  - **Research & clickable references:** Run live web research to verify facts, numbers, and claims, and include clickable reference links for verification.
  - **Mobile-optimized tables:** Keep all comparison tables inside `.wide-block > .table-wrap` with concise columns so they read cleanly on phones.
  - **Zero em-dashes (`—`) or en-dashes (`–`):** Never use em-dashes or en-dashes in user-facing copy; use commas, periods, or colons.
  - **No AI cliché words:** Never use *elevate, unlock, seamless, next-gen, revolutionize, empower, streamline, supercharge, cutting-edge, game-changer, delve, tapestry, foster, leverage, robust, holistic*.
- **Layout Rules:**
  - Keep `45-75ch` prose width (`--max-prose: 68ch`) and `>= 44px` touch targets on buttons/links.
  - No decorative eyebrow pills above headings, no `border-left` callout stripes, and no emoji icons (use inline SVGs).
- **Engaging & Lively Article Elements (Use As Needed, Never Forced):**
  - Never repeat points or ship walls of text; keep every post lively, scannable, and mobile-friendly.
  - **TL;DR:** Add a concise `<details class="myth-box" open>` summary at the top when it helps fast readers.
  - **Illustrations:** Add inline editorial illustrations (`.inline-figure`) between sections to break up text and bring key ideas to life.
  - **Timeline:** Use the responsive `.journey-timeline` (horizontal on desktop, vertical on mobile) whenever the story follows a progression or journey.
  - **References at the End:** Place verified scientific or factual references in a single collapsible `<details class="myth-box">` at the end of the article (never repeated across sections).
  - **Other Lively Elements:** Use Do/Don't lists, collapsible myth-vs-fact cards (`.myth-box`), or compact comparison tables whenever the content calls for them.
