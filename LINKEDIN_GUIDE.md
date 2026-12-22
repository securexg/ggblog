# LinkedIn Post & Graphic Style Guide

Use this guide whenever creating, formatting, or scheduling LinkedIn posts from Inklog articles, voice dictations, or trending topics.

## 1. Post Structure & Copy Rules
- **Substantial Yet Scannable (~180–260 words):** Never make posts too short or surface-level. Include rich context, concrete examples, and practical takeaways while keeping the layout light and airy.
- **Hook (First 2 Lines):** Short, punchy, 1-2 line opening that stops the scroll. No fluff.
- **Best Use of Spacing:** Keep paragraphs to 1-2 short lines with blank lines between blocks so readers can breathe.
- **Clean Markers & Unicode Bolds:** Use clean numbered markers (`01.`, `02.`, `03.`) and `•` with Unicode Bold text for section headers and key phrases (e.g., `01. 𝗥𝗲𝗹𝗲𝗻𝘁𝗹𝗲𝘀𝘀 𝗨𝗽𝗴𝗿𝗮𝗱𝗲𝘀`). Avoid kiddish/decorative emojis, and **never** use raw Markdown `**bold**` asterisks since LinkedIn does not render Markdown.
- **Best Use of Bullet Points:** Every bullet (`•` or `1️⃣`) must sit on its own new line. Keep each bullet crisp and practical.
- **Trending Natural Keywords:** Weave in relevant, high-discovery industry keywords naturally and spaciously (without keyword stuffing).
- **No Clothing/Outfit Examples:** Avoid using wardrobe/outfit examples; keep examples universal (food, workspace, tools, focus, business, mindset).
- **Voice & Hygiene:** Zero em-dashes (`—`) or en-dashes (`–`), zero AI cliché words, natural human tone.
- **CTA & Hashtags:** End with 1 genuine question for engagement + 4-6 relevant, high-reach hashtags.
- **Native Reach:** Prefer native text + image posts over external link cards unless explicitly sharing a blog link.

## 2. Graphic & Visual Guidelines (Signature Anti-AI-Slop System)
- **One Strong Heading + Miniaturized Visual Summary:** Every LinkedIn graphic should act as a **saveable, minimized visual version** of the post, pairing **one punchy heading** (`Satoshi`) with structured visual data or real assets.
- **Starting Feb 07, 2027 Batch (Rotate Across 4 Distinct Layouts):**
  1. **Cheat-Sheet Matrix:** 3-column table (`Tool | Role | Cost`) with real official logos and compact pill badges (`Free`, `$20/mo`).
  2. **Ecosystem / Moat Map:** Horizontal rows on warm subtle dot-grid paper showing real app icons, grouped capability chips, and tiny 3-block strength bars (`Speed · Cost · Control`).
  3. **Delta Bar Chart:** Side-by-side comparison bars (e.g., *Before vs. After* or *2025 vs. 2026*) with tabular numerals and `+` / `-` delta badges.
  4. **Real Photo Headline Card:** Public-domain portrait or real photo + dark bottom gradient + 1 crisp headline takeaway.
- **Real Assets Only:** Whenever a post references real brands, tools, or public figures, use **real official SVG/PNG logos and real photos** instead of generic AI illustrations.
- **Signature Canvas & Typography:** Warm cream (`#FAF9F6`) with subtle dot-grid/graph-paper texture (`radial-gradient(#DFDDD5 1.3px, transparent 1.3px)`, `24px 24px`), `Satoshi` (headings), `Inter` (rows/labels), `JetBrains Mono` (numbers, deltas, dates, tabular numerals), and **`Caveat`** (handwritten human accents for small labels, captions, and bottom notes — always add a bit of extra `word-spacing`, e.g., `0.08em–0.12em`, so words breathe cleanly).
- **Palette:** Charcoal (`#141413`), muted ink (`#4A4A48`), subtle border (`#E5E4DF`), muted teal (`#0F766E`), and terracotta (`#C83E37`) for costs, warnings, or trade-offs.
- **Format & Rendering:** 1200x1200 square JPEG under **300KB**. Render HTML cards headlessly via Brave Browser Nightly (`/Applications/Brave Browser Nightly.app/Contents/MacOS/Brave Browser Nightly --headless --disable-gpu --virtual-time-budget=5000 --screenshot=... --window-size=1200,1200`) and compress with `sips`.
- **Private Review Preview:** Keep `https://inklog-li-review-1214.surge.sh` (PIN: `1234`) updated with queued posts sorted **latest first**.

## 3. Publishing & Scheduling
- **Queue Structure:** Save each queued post in `linkedin-queue/<slug>/` with `post.txt`, `image.jpg`, and `schedule.txt` (`YYYY-MM-DD HH:MM` in IST, varied natural daytime times).
- **Current Queue Status (as of Dec 22, 2026):** Scheduled alternate days through **Feb 05, 2027** (23 posts queued after Dec 15, 17, 19, 21 archived in `linkedin-queue/posted/`). Next batch starts **Feb 07, 2027**.
- **GitHub Actions Cron:** `.github/workflows/linkedin-scheduler.yml` runs every 30 minutes during daytime IST (`*/30 3-14 * * *` UTC), publishes any due folder using the `LINKEDIN_AUTH` GitHub Secret (60-day OAuth token created Dec 14, 2026; refresh around **Feb 10–12, 2027**), and archives it to `linkedin-queue/posted/`.
- **Publish Manually:**
  ```bash
  python3 /Users/gaurav/Documents/Webs/blog/scripts/linkedin_post.py --file <post.txt> --image <graphic.jpg>
  ```
