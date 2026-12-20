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

## 2. Graphic & Visual Guidelines
- **One Strong Heading + One Rich Graphic:** Every LinkedIn image should have **one strong, punchy heading** (`Satoshi`) paired with **one rich visual**. Whenever a post references real brands, tools, or public figures, use **real official logos and real photos** instead of generic AI illustrations so the feed never looks like AI slop.
- **Match Inklog Typography:** Use `Satoshi` for headings, `Inter` for body/subtitles, and `JetBrains Mono` for kickers/labels.
- **Palette:** Warm canvas (`#FAF9F6`), deep charcoal (`#141413`), muted ink (`#4A4A48`), subtle border (`#E5E4DF`), and muted teal (`#0F766E`) / terracotta (`#C83E37`) accents.
- **Format:** 1200x1200 square JPEG under 300KB for crisp mobile feed rendering.

## 3. Publishing & Scheduling
- **Queue Structure:** Save each queued post in `linkedin-queue/<slug>/` with `post.txt`, `image.jpg`, and `schedule.txt` (`YYYY-MM-DD` in IST).
- **GitHub Actions Cron:** `.github/workflows/linkedin-scheduler.yml` runs daily around **10:00 AM IST** (`20 4 * * *` UTC), publishes any due folder using `LINKEDIN_AUTH` secret, and archives it to `linkedin-queue/posted/`.
- **Publish Manually:**
  ```bash
  python3 /Users/gaurav/Documents/Webs/blog/scripts/linkedin_post.py --file <post.txt> --image <graphic.jpg>
  ```
