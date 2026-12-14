# LinkedIn Post & Graphic Style Guide

Use this guide whenever creating, formatting, or scheduling LinkedIn posts from Inklog articles, voice dictations, or trending topics.

## 1. Post Structure & Copy Rules
- **Hook (First 2 Lines):** Short, punchy, 1-2 line opening that stops the scroll. No fluff.
- **Mobile-First Spacing:** Keep paragraphs to 1-2 short lines with blank lines between blocks.
- **Section Headers:** Use a clean icon + Unicode Bold text (e.g., `🏠 𝗜𝗻 𝗣𝗲𝗿𝘀𝗼𝗻𝗮𝗹 𝗟𝗶𝗳𝗲`) — **never** raw Markdown `**bold**` asterisks, since LinkedIn does not render Markdown.
- **Bullets on New Lines:** Every bullet (`•` or `1️⃣`) must be on its own line. Keep each bullet concrete and practical.
- **No Clothing/Outfit Examples:** Avoid using wardrobe/outfit examples; keep examples universal (food, workspace, tools, focus, business, mindset).
- **Voice & Hygiene:** Zero em-dashes (`—`) or en-dashes (`–`), zero AI cliché words, natural human tone.
- **CTA & Hashtags:** End with 1 genuine question for engagement + 4-6 relevant hashtags.
- **Native Reach:** Prefer native text + image posts over external link cards unless explicitly sharing a blog link.

## 2. Graphic & Visual Guidelines
- **Not an "AI Slop" Text Slab:** Never just stack plain text boxes. Pair clean editorial typography with a real visual graphic, illustration, or segmented visual diagram.
- **Match Inklog Typography:** Use `Satoshi` for headings, `Inter` for body, and `JetBrains Mono` for kickers/labels.
- **Palette:** Warm canvas (`#FAF9F6`), deep charcoal (`#141413`), muted ink (`#4A4A48`), subtle border (`#E5E4DF`), and muted teal accent (`#0F766E`).
- **Creative Freedom:** Keep graphics clean, segmented, and easy on the eyes, while varying the layout per post (e.g., magazine cover + editorial illustration, before/after split, visual timeline, 2-column comparison, or clean workflow diagram).
- **Format:** 1200x1200 square (or 1200x1500 portrait) JPEG under 300KB for crisp mobile feed rendering.

## 3. Publishing & Scheduling
- **Publish Immediately:**
  ```bash
  python3 /Users/gaurav/Documents/Webs/blog/scripts/linkedin_post.py --file <post.txt> --image <graphic.jpg>
  ```
- **Schedule:** Use Antigravity's `schedule` tool (`DurationSeconds` or `CronExpression`) to run `linkedin_post.py` automatically when Antigravity is open.
