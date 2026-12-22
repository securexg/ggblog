# Inklog & LinkedIn — Agent Instructions

Two separate tracks live in this repo:
1. **Inklog (`https://inklog.pages.dev/`)** — Anonymous personal blog on Cloudflare Pages.
2. **LinkedIn Automation (`linkedin-queue/` + GitHub Actions)** — Scheduled personal LinkedIn feed posts & graphics.

---

## 1. Repo & Deploy Essentials
- **Path:** `/Users/gaurav/Documents/Webs/blog` | **Repo:** `https://github.com/securexg/ggblog` (`main`)
- **Cloudflare:** Account `7eb4c77c0d1e33504035e2c2403a0682` (`Simply Plugged`) | Pages project: `inklog`
- **Git Sync Rule:** Always run `git pull --rebase --autostash origin main` before pushing — GitHub Actions commits archived posts to `linkedin-queue/posted/`.

```bash
# Blog publish (only run wrangler when blog files changed)
cd /Users/gaurav/Documents/Webs/blog
git pull --rebase --autostash origin main
git add -A && git commit -m "Publish: <summary>" && git push origin main
CLOUDFLARE_ACCOUNT_ID=7eb4c77c0d1e33504035e2c2403a0682 wrangler pages deploy . --project-name=inklog --branch=main
```
Verify `https://inklog.pages.dev/` and `/posts/<slug>` return `HTTP/2 200` via `curl -sI`.

---

## 2. Track 1 — Inklog Blog
- **Current state:** 11 HTML files in `posts/`. Template: `posts/keeping-a-simple-notebook.html`.
- **Index sync:** Add `<article class="post-card">` at the top of `#postGrid` in `index.html` with lowercase `data-tag`, `data-title`, `data-desc`; add `#filterGroup` button if new tag.
- **Anonymity:** Never mention the author's name, email, GitHub, Cloudflare, HTML, or dictation/transcripts in public copy.
- **Depth & Structure:** Preserve the author's voice without over-trimming. Write detailed articles with clear `<h2>`/`<h3>` anchor IDs, a clickable `.toc-box` Table of Contents at the top, short paragraphs, bullets, bold key terms, and verified references in one collapsible `<details class="myth-box">` at the end.
- **Key CSS Gotchas (`style.css`):**
  - Always wrap content inside `<details class="myth-box">` with `<div class="myth-box-body">...</div>` (otherwise padding and top border break).
  - Use `<nav class="toc-box"><p class="toc-title">Table of Contents</p><ol>...</ol></nav>` for the Table of Contents (uses soft muted-teal `#F4F8F7` tint).
  - Keep comparison tables inside `.wide-block > .table-wrap`; use `.journey-timeline` (horizontal desktop / vertical mobile) when a story shows progression.
- **Design & Copy:**
  - Fonts: `Satoshi` (headings), `Inter` (body, `1.12rem`, `line-height: 1.68`), `JetBrains Mono` (metadata/tags).
  - Palette: Canvas `#FAF9F6`, Surface `#FFFFFF`, Subtle `#F3F2EE`, Ink `#141413`, Muted `#4A4A48`, Border `#E5E4DF`, Accent `#0F766E`.
  - No eyebrow pills, no `border-left` callout stripes, no emoji icons in blog posts (inline SVGs only).
  - Zero em-dashes (`—`) or en-dashes (`–`); zero AI cliché words (*elevate, unlock, seamless, next-gen, revolutionize, empower, streamline, supercharge, cutting-edge, game-changer, delve, tapestry, foster, leverage, robust, holistic*).
- **Images & Social Previews:**
  - Save under `images/<slug>/` and compress (`sips -Z 1200 -s formatOptions 70`) so `hero.jpg` stays **<300KB** (WhatsApp drops `og:image` previews over ~300KB).
  - Set `og:url` without `.html` (Cloudflare Pages redirects `.html` -> pretty URL with `308`), and include `og:image:type`, `og:image:width`, `og:image:height`.

---

## 3. Track 2 — LinkedIn & GitHub Actions
Full copy/visual spec: [LINKEDIN_GUIDE.md](LINKEDIN_GUIDE.md).

### Current State (as of Dec 23, 2026)
- **Posted & archived (`linkedin-queue/posted/`):** 4 posts (`minimalism`, `2026-12-17-back-to-terminal`, `2026-12-19-busy-vs-showing-busy`, `2026-12-21-productivity-app-loop`).
- **Queued (`linkedin-queue/`):** 23 posts running alternate days from **Dec 23, 2026** (`2026-12-23-founder-podcast-parody`) through **Feb 05, 2027** (`2027-02-05-future-of-dictation-voice`). Next batch starts **Feb 07, 2027**.
- **Auth & Secret:** `LINKEDIN_AUTH` stored in local `keys` vault and GitHub Actions Secrets (`securexg/ggblog`). Created Dec 14, 2026 — **60-day expiry; refresh around Feb 10–12, 2027**. (Client ID/Secret live in `keys` bundle `LINKEDN/{api_key,api_secret}`.)
- **Private Preview:** `https://inklog-li-review-1214.surge.sh` (PIN: `1234`, sorted **latest first**).

### Automation & Scripts
- `linkedin-queue/<slug>/` contains `post.txt`, `image.jpg` (<300KB), and `schedule.txt` (`YYYY-MM-DD HH:MM` in IST, varied natural daytime times).
- `.github/workflows/linkedin-scheduler.yml` runs every 30 min during daytime IST (`*/30 3-14 * * *` UTC) via `scripts/publish_next_queued.py`, skips folders without a due `schedule.txt`, publishes via `scripts/linkedin_post.py`, and moves posted folders to `linkedin-queue/posted/`.
- `scripts/linkedin_post.py` reads `LINKEDIN_AUTH` from env first, falling back to `keys get LINKEDIN_AUTH`. Uses `/v2/userinfo` + `/v2/assets?action=registerUpload` + `/v2/ugcPosts` (immediate publish only; API does not support drafts, native scheduling, or Markdown bold).

### Graphics, Assets & Rendering
- **Rendering:** Chrome is not installed on this Mac — render 1200x1200 HTML cards headlessly via **Brave Browser Nightly** (`/Applications/Brave Browser Nightly.app/Contents/MacOS/Brave Browser Nightly --headless --disable-gpu --virtual-time-budget=5000 --screenshot=... --window-size=1200,1200`) and compress with `sips` (<300KB).
- **Visual System (Feb 07, 2027 batch onward):** Rotate across 4 anti-AI-slop infographic layouts on `#FAF9F6` dot-grid paper (`radial-gradient(#DFDDD5 1.3px, transparent 1.3px)`, `24px 24px`): **Cheat-Sheet Matrix**, **Ecosystem / Moat Map**, **Delta Bar Chart** (keep simple, never cluttered), and **Real Photo Headline Card**.
- **Typography:** `Satoshi` (headline), `Inter` (rows/labels), `JetBrains Mono` (numbers/dates), **`Caveat`** (handwritten small labels/captions — always add `word-spacing: 0.08em–0.12em`).
- **Real Assets First:** Extract installed macOS app icons from `/Applications/<App>.app/Contents/Resources/*.icns` (Antigravity, Command Code), pull official brand SVGs from `unpkg.com/simple-icons` or `@lobehub/icons-static-svg`, and use NASA Images API for public-domain portraits.
- **Image Gen Fallback:** Use `image-generator` for editorial illustrations; if quota-limited (`429`), use `DEEP_KEY` (`black-forest-labs/FLUX-1-schnell` via `https://api.deepinfra.com/v1/openai/images/generations`).
- **Copy Rules:** ~180–260 words, short 1–2 line blocks, new-line bullets, clean numbered markers (`01.`, `02.`) + Unicode bolds (avoid kiddish emojis, never raw `**`), no clothing/outfit examples, zero em-dashes/clichés, 4–6 hashtags.
