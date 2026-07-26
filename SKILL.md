---
name: track-brand-launches
description: Research and record brand new product launches and brand activities from official Weibo or Xiaohongshu accounts over a post-publication date range, with brand-specific platform priority and product-category scope. Use when the user asks to identify, track, audit, or summarize a brand's 新品, 上新, 上市, 首发, 发售, 联名, 新店开业, 代言人, 快闪, 展览, 赛事, 社群活动, or 线上活动 from a brand official account, especially when the input is only a brand name or official account name/link plus dates.
---

# Track Brand Launches

## Overview

Use this skill to produce two evidence-based trackers from brand official media accounts: a product launch table and a separate activity table. Default to brand/account-entry semi-automation: the user should usually only need to provide a brand name or official account name/URL and a post-publication date range. Use brand routing to decide whether Weibo or Xiaohongshu is the primary platform and which product categories are in scope. Ask for screenshots or single-post links only when platform access, search, or ambiguity blocks progress.

## Required Input

Collect these before researching:

- Brand name, official Weibo account name/URL, or official Xiaohongshu account name/URL.
- Official media post-publication date range with start and end dates.

Accept optional inputs when provided: brand aliases, product lines, excluded categories, primary platform, official account names/URLs, target output format, existing launch table, known product keywords, or whether new colorways should count as launches.

Read `references/brand-routing.md` before collecting posts. If the brand is listed there, apply its primary platform and product-category scope by default. If the brand is not listed and the user has not specified platform and categories, ask which platform should be primary and which product categories to track before researching.

The date range filters which official posts to inspect, not which launch dates to include. If a post published inside the requested range announces a product launching after the range end, include that product. If a post clearly announces a new product but gives no concrete launch date, include it with an empty `launch_date` and `launch_date_type = 不确定`.

Format the tracking period in result tables as month.day-month.day. For example, `2026-07-13 至 2026-07-19` becomes `7.13-7.19`.

## Platform Access Policy

- First try to collect posts through a logged-in browser session on the brand's primary platform whenever the user has not already refused login in the conversation.
- For Weibo-primary brands, start with the official Weibo account. For Xiaohongshu-primary brands, start with the official Xiaohongshu account.
- For Xiaohongshu-primary brands, prefer logged-in visible-browser collection over public search and over any API-like or Cookie-based scraper. Read `references/xhs-visible-browser-mode.md` before collecting Xiaohongshu posts.
- For Xiaohongshu-primary brands, first establish a controllable visible Chrome session. If no Chrome DevTools endpoint is available, guide the user to open the official Xiaohongshu account page in a Chrome window started with a local DevTools port, preferably via `scripts/open_xhs_chrome_devtools.ps1`. Wait for the user to log in or scan the QR code and confirm the account page is visible before collecting.
- For Xiaohongshu-primary brands, the default high-recall path is: collect all visible official note links/cards in the requested post-date window, parse those known links with `references/xhs-external-parser-mode.md` when a local parser is available, then classify from parsed full text and dates. Do not make a final no-launch/no-activity conclusion from card titles alone when link parsing was available but skipped.
- For Xiaohongshu-primary brands, check for a local XHS-Downloader checkout before the parsing step. Look only in the current workspace's `xhs-downloader-tool`, the parent workspace's `xhs-downloader-tool`, and user-provided paths. If it is missing, tell the user that the recommended parser is `https://github.com/JoeanAmier/XHS-Downloader`, offer manual install commands or `scripts/install_xhs_downloader.ps1`, and ask for approval before downloading or installing anything.
- If a logged-in session is unavailable and the user has not refused login, briefly ask the user to log in to the target platform in Chrome or the selected browser and tell Codex when ready. If the user declines, says to skip login, or has already refused login earlier in the conversation, do not ask again for the same task; proceed directly to public aggregation/search.
- Use public aggregation pages only after logged-in collection is unavailable, refused, or insufficient. Treat `sina.cn/media/{uid}` and similar aggregation pages as initial post lists, not full coverage.
- Prefer visible browser pages, public search/index pages, and specific post pages over unofficial direct API calls.
- Do not read, export, save, or ask the user to paste Xiaohongshu Cookie values. Do not use proxy pools, signature-generation tools, parallel scraping, or automated anti-bot bypass tools inside this skill.
- Treat Weibo `432`, Xiaohongshu login walls, captcha, anti-bot pages, rate limits, or repeated empty/error responses as terminal blocks for that access path in the current session.
- After one terminal block from the same API/access path, stop retrying it. Do not keep changing user agents, referers, or request headers, and do not repeatedly request approval for the same blocked API.
- Continue with public-index and browser-visible evidence, then record any missing dates as a concise coverage gap.
- Coverage gap wording should be short and final-result oriented, such as: `覆盖缺口：7.18-7.19 未能通过公开索引/可见页面全量确认，可能存在漏收。`

## Workflow

1. Resolve brand routing and the official account.
   - Read `references/brand-routing.md` and normalize brand spelling, capitalization, Chinese names, abbreviations, and aliases.
   - If the listed brand is matched, apply its primary platform and product-category scope by default.
   - If the brand is not listed and the user has not specified a primary platform or product categories, ask for both before collecting posts.
   - If the user provides only a brand name, identify the official account on the primary platform first and record the account URL. Use the secondary platform only for corroboration, backfill, or when primary-platform access fails.
   - If multiple plausible official accounts exist, use verification marks, profile copy, brand site links, pinned posts, account naming, and user-provided context to choose; ask only when still ambiguous.

2. Collect official posts published in the date range.
   - First attempt collection with a logged-in browser session on the primary platform when available or when the user can log in.
   - If no logged-in session is available and the user has not already refused login, ask once for the user to log in and confirm readiness.
   - If the user refuses login or has already refused login in the conversation context, skip login prompting and proceed to public aggregation/search directly.
   - Do not require the user to provide every post.
   - Treat the requested date range as the official post publication window only.
   - Keep posts in scope even when their launch, preorder, or on-sale date falls after the requested post window.
   - Filter launch candidates to the product categories in `references/brand-routing.md` or the user's specified scope. Do not include out-of-scope product categories unless the post also contains an in-scope product.
   - Use `sina.cn/media/{uid}` and similar aggregation pages only as initial seed lists for Weibo; never treat them as complete official timelines.
   - For Xiaohongshu-primary brands, follow `references/xhs-visible-browser-mode.md`: first confirm or start a Chrome DevTools visible-browser session, have the user log in or scan if needed, use the logged-in official account page, slowly inspect the date range, collect all visible official note links/cards in the requested window, and keep card title/date snippets only as seed metadata.
   - Do not use headless Chrome, static HTML requests, public search, or secondary-platform search as the first Xiaohongshu-primary collection path unless the user refuses login/DevTools or the visible-browser path is blocked.
   - If Xiaohongshu detail pages block full text but note links are available, follow `references/xhs-external-parser-mode.md`, check or install-guide XHS-Downloader as needed, and parse the known links before classifying. If the parser is unavailable/refused or fails for some links, keep those notes as reviewable candidates instead of dropping them based on title alone.
   - If Xiaohongshu DOM/text extraction is incomplete and link parsing is unavailable or insufficient, ask the user for a screenshot, copied note text, or candidate note links instead of trying API/Cookie/anti-bot bypass paths.
   - Respect platform limits. If login, captcha, infinite scroll, deleted posts, rate limits, Weibo `432`, or Xiaohongshu anti-bot/login walls prevent coverage, stop that blocked access path, state the concise coverage gap, and continue with available evidence.

3. Extract launch and activity candidates.
   - Treat the official account as the primary source.
   - Capture post date, specific post URL, source account name, text, visible product names, series names, item codes, images or packaging clues, campaign names, purchase links, e-commerce links, city names, and explicit launch timing.
   - Never use the account homepage URL as a result link when a specific post URL is available. Use the exact official media post URL that contains the launch or activity evidence.
   - For Xiaohongshu-primary brands, prefer parsed note metadata/full copy from `scripts/xhs_downloader_extract.py` or normalized external exports over card titles. Use card titles alone only as a last fallback, and mark any title-only row as needing review.
   - If a post clearly says a product is new but gives no future launch/preorder/on-sale date, fill `发售时间` with the post publication date in `YYYY/M/D` format when the copy uses signals such as 上新, 新品, 全新, 现已登陆, 现已登录, 现已发布, 现已上线, 现已发售, or 现已开售.
   - Read `references/classification-rules.md` before resolving fuzzy cases.

4. Classify product launches.
   - High confidence: official post clearly says 上新, 新品上市, 首发, 发售, 开售, or equivalent and includes concrete time plus product/series/SKU evidence.
   - Medium confidence: official post uses weak "new" language or launch-like framing but needs historical search or external corroboration.
   - Medium confidence: official post is product-promotion content centered on the product itself, even without explicit 全新/上新/发售 wording, when it includes a concrete product name, series, SKU, visual product focus, selling points, or purchase-oriented wording.
   - Do not apply the product-promotion medium-confidence rule to posts that explicitly frame the content as 明星同款, 上身, 上脚, 身着, 穿着, 佩戴, or a celebrity/ambassador wearing a product, unless the post also has explicit launch/new-product wording.
   - Low confidence / exclude: evidence points to regular campaign, restock, old product, KOL seeding, giveaway, discount event, or ambiguous content without launch evidence.

5. Extract activities separately.
   - Put activities in a separate activity table, never mixed into the launch table.
   - Collect these activity types by default: 新店开业, 代言人, 快闪, 展览, 赛事, 社群活动, 线上活动.
   - For 赛事, 社群活动, 快闪, 展览, and 线上活动, record only posts that announce the activity start, open registration, recruit participants, invite visits, or give concrete participation details.
   - For 新店开业 and 代言人 announcements, record the official announcement post; do not require recruitment wording.
   - Exclude activity recap posts, process photos, results, aftermovies, check-in albums, celebrity outfit posts, and ambassador/product wearing posts unless they are also the official announcement or recruitment post.
   - After extraction, deduplicate the activity table by activity name and event identity. Keep one announcement/recruitment/start post per activity; prefer the earliest official recruitment/announcement post with concrete time, place, or participation details.
   - If an activity seems relevant but does not fit the allowed campaign/activity types, assign a concise custom `activity_type` with `（存疑）`.
   - For `activity_content`, copy the complete activity post copy directly instead of rewriting or summarizing it.

6. Corroborate medium-confidence launch candidates.
   - Generate keyword variants from product name, short name, series, item code, collaboration name, and visual packaging text.
   - Search earlier official posts on the primary platform for the same product and compare text plus images to avoid mistaking old products or new colorways for new launches.
   - Use the secondary official platform, e-commerce listings, and earlier consumer reviews as supporting evidence or disproof, not as stronger evidence than a clear primary-platform official post.

7. Run reverse backfill search before final output.
   - Before producing final tables, search for missed official posts using brand name + each date in the tracking range + launch keywords.
   - Required launch keywords include at least: 联名, 合作, 上新, 新款, 新品, 即将上线, 上线, 发售, COMING SOON.
   - Include Chinese and English brand aliases when known or discoverable.
   - Include the primary platform name in searches when useful, such as 小红书, XHS, 微博, or Weibo.
   - Execute at least one public search for each date in the tracking period. For Xiaohongshu-primary brands, at least one daily backfill search should target Xiaohongshu-visible results or include 小红书/XHS in the query when direct site search is blocked. If a discovered official single post/note was not in the seed list, add it to the candidate pool and classify it before final output.
   - Do not rely only on `sina.cn/media/{uid}` aggregation pages as full coverage.

8. Output two evidence-first tables.
   - Always separate results into a launch table and an activity table, even if one table is empty.
   - For launch rows, include the tracking period, brand, launch date, product name, collaboration status, collaboration base product, earliest official media source account, specific source post link, e-commerce listing status, e-commerce link, confidence, and review reason.
   - For activity rows, include the tracking period, brand, activity name, copied activity content, activity type, specific activity post link, and city.
   - Before finalizing, state concise coverage gaps for any dates or platform paths that could not be checked, including failed logged-in collection, public aggregation gaps, reverse-search gaps, and blocked API paths.
   - When asked for files, use `scripts/make_launch_tracker.py` to create launch and/or activity CSV templates.

## References

- Read `references/classification-rules.md` for launch signals, exclusion rules, date precedence, collaboration handling, and accuracy caveats.
- Read `references/brand-routing.md` before account resolution or collection to determine primary platform, product-category scope, and known aliases.
- Read `references/xhs-visible-browser-mode.md` before collecting Xiaohongshu-primary brands or when the user asks to use logged-in Xiaohongshu pages.
- Read `references/xhs-external-parser-mode.md` when Xiaohongshu note links are available but the web detail page blocks full text, or when the user asks to use XHS-Downloader / external exports.
- Use `scripts/open_xhs_chrome_devtools.ps1` when a Xiaohongshu-primary task needs a user-visible Chrome window with a local DevTools port.
- Use `scripts/install_xhs_downloader.ps1` only after user approval when XHS-Downloader is missing and the user wants Codex to install the local parser from `https://github.com/JoeanAmier/XHS-Downloader`.
- Read `references/output-schema.md` before producing any final Markdown table, CSV, spreadsheet, or database row.

## Deliverable Standards

- Prefer exact dates over relative wording. For Chinese platforms, interpret dates in China time unless the source clearly says otherwise.
- In result tables, use `7.13-7.19` style for tracking periods and `2026/7/13` style for launch dates.
- Preserve evidence links and short source quotes when available; keep quotes brief.
- Use specific official media post links in result rows. If only an account homepage is accessible, leave the row link blank or mark it as an access gap rather than presenting the homepage as the post link.
- Mark platform-access gaps explicitly and concisely, such as `覆盖缺口：7.18-7.19 未能通过公开索引/可见页面全量确认，可能存在漏收。`
- Do not overstate certainty. Use confidence labels and review flags when evidence is incomplete.
- Ask the user for fallback materials only after attempting account-entry collection and targeted searches.
