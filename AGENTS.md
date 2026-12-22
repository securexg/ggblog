# Inklog & LinkedIn — Agent Instructions

This workspace manages two separate tracks:
1. **Inklog (`https://inklog.pages.dev/`)** — Anonymous personal blog deployed to Cloudflare Pages.
2. **LinkedIn Automation (`linkedin-queue/` + GitHub Actions)** — Scheduled personal LinkedIn posts & graphics.

---

## 1. Project & Deployment Info
- **Local Path:** `/Users/gaurav/Documents/Webs/blog`
- **GitHub Repo:** `https://github.com/securexg/ggblog` (`main` branch)
- **Cloudflare Account ID (`Simply Plugged`):** `7eb4c77c0d1e33504035e2c2403a0682`
- **Cloudflare Pages Project:** `inklog` (`https://inklog.pages.dev/`)

### Blog Publish Workflow (Run After Blog Edits)
```bash
cd /Users/gaurav/Documents/Webs/blog
git add -A
git commit -m "Publish: <short summary>"
git push origin main
CLOUDFLARE_ACCOUNT_ID=7eb4c77c0d1e33504035e2c2403a0682 wrangler pages deploy . --project-name=inklog --branch=main
```
Verify `https://inklog.pages.dev/` and `/posts/<slug>` return `HTTP/2 200` via `curl -sI`.

---

## 2. Inklog Blog Rules (Track 1)
- **Structure:** Use `posts/keeping-a-simple-notebook.html` as template (`og:image` meta tags, progress bar, `.article-header`, `.article-hero-img`, `.prose`, `.wide-block > .table-wrap`, `.inline-figure`, `.share-bar`, anonymous footer).
- **Index Updates:** Add `<article class="post-card">` at the top of `#postGrid` in `index.html` with lowercase `data-tag`, `data-title`, `data-desc`; add filter button in `#filterGroup` if new tag; update `"Latest"` nav link.
- **Anonymity:** Never mention the author's name, email, GitHub, Cloudflare, HTML, or dictation/transcripts in public copy.
- **Writing & Depth:** Preserve the author's voice and points without over-trimming. Write detailed, impactful articles organized into clear `<h2>`/`<h3>` subtopics with anchor IDs, a clickable **Table of Contents** at the top, short paragraphs, bullet points, bold key terms, and live-verified references in a single collapsible `<details class="myth-box">` at the end.
- **Design & Typography:**
  - Fonts: `Satoshi` (headings), `Inter` (body, `1.12rem`, `line-height: 1.68`), `JetBrains Mono` (metadata/tags).
  - Palette: Canvas `#FAF9F6`, Surface `#FFFFFF`, Subtle `#F3F2EE`, Ink `#141413`, Muted `#4A4A48`, Border `#E5E4DF`, Accent `#0F766E`.
  - Lively elements as needed (never forced): `<details class="myth-box" open>` TL;DR, `.inline-figure` visuals, `.journey-timeline`, Do/Don't lists, compact tables.
  - No decorative eyebrow pills, no `border-left` callout stripes, no emoji icons in blog articles (use inline SVGs).
- **Images:** Save under `images/<slug>/` and compress (`sips -Z 1200 -s formatOptions 70`) so `hero.jpg` stays under **300KB**. Verify any external URLs return `HTTP 200`.
- **Copy Hygiene:** Zero em-dashes (`—`) or en-dashes (`–`); zero AI cliché words (*elevate, unlock, seamless, next-gen, revolutionize, empower, streamline, supercharge, cutting-edge, game-changer, delve, tapestry, foster, leverage, robust, holistic*).

---

## 3. LinkedIn & GitHub Actions Flow (Track 2)
Full formatting and visual rules live in [LINKEDIN_GUIDE.md](LINKEDIN_GUIDE.md). Key essentials:
- **Queue Structure:** Each scheduled post sits in `linkedin-queue/<slug>/` with `post.txt`, `image.jpg` (<300KB), and `schedule.txt` (`YYYY-MM-DD HH:MM` in IST, varied natural daytime times).
- **Automated Publishing:** `.github/workflows/linkedin-scheduler.yml` runs every 30 minutes during daytime IST (`*/30 3-14 * * *` UTC) via `scripts/publish_next_queued.py`, uses the `LINKEDIN_AUTH` GitHub Secret (60-day OAuth token; refresh every ~55–60 days), publishes due posts via `scripts/linkedin_post.py`, and archives them to `linkedin-queue/posted/`.
- **Local / Manual Publish:** `scripts/linkedin_post.py` reads `LINKEDIN_AUTH` from env first, falling back to `keys get LINKEDIN_AUTH`.
- **Visual System (Next Batch — Feb 07, 2027 Onward):** Rotate across 4 anti-AI-slop infographic layouts on `#FAF9F6` dot-grid paper using real official logos/photos, `Satoshi`/`Inter`/`JetBrains Mono`, and handwritten `Caveat` accents (with extra `word-spacing: 0.08em–0.12em`): **Cheat-Sheet Matrix**, **Ecosystem / Moat Map**, **Delta Bar Chart** (keep simple, never cluttered), and **Real Photo Headline Card** (details in [LINKEDIN_GUIDE.md](LINKEDIN_GUIDE.md)).
- **Current Queue & Review:** Scheduled through **Feb 05, 2027** (`linkedin-queue/`). Refresh 60-day `LINKEDIN_AUTH` secret around **Feb 10–12, 2027**. Private preview: `https://inklog-li-review-1214.surge.sh` (PIN: `1234`, sorted **latest first**).
- **Card Rendering:** Render 1200x1200 HTML cards headlessly via Brave Browser Nightly (`/Applications/Brave Browser Nightly.app/Contents/MacOS/Brave Browser Nightly`) and compress via `sips` (<300KB).
- **Image Generation Fallback:** Prefer real logos/photos or structured infographics first; when editorial art is needed, use `image-generator` (fallback: `DEEP_KEY` `black-forest-labs/FLUX-1-schnell` via DeepInfra) and composite into 1200x1200 cards (<300KB).
- **LinkedIn Copy Rules:** ~180–260 words, short 1–2 line blocks, new-line bullets, clean numbered markers (`01.`, `02.`) + Unicode bolds (avoid kiddish emojis, never raw `**`), no clothing/outfit examples, zero em-dashes/clichés, 4–6 hashtags.
