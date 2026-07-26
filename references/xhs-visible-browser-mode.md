# Xiaohongshu Visible-Browser Mode

Use this reference when the brand's primary platform is Xiaohongshu or when the user asks to use a logged-in Xiaohongshu browser session.

## Goal

Improve coverage for Xiaohongshu-primary brands by reading content visible in a logged-in browser page, while keeping account-risk and anti-bot behavior low.

This mode is a semi-automated evidence collection path. It improves coverage compared with public search, but it is not proof of full account coverage.

## Allowed Actions

- Use the browser session the user has already logged into.
- If the user says a logged-in Xiaohongshu page is already open, inspect or attach to that visible browser/session first when the environment supports it. Do not fall back to public search before trying the available logged-in page.
- Prefer a user-visible Chrome window with a local DevTools endpoint such as `http://127.0.0.1:9222/json/version`. Use this endpoint only to inspect the visible DOM and page URLs for the task.
- If no controllable Chrome session exists, guide the user to open one with `scripts/open_xhs_chrome_devtools.ps1`, then wait for the user to log in or scan the QR code and confirm the official account page is visible.
- Open the confirmed official Xiaohongshu account page or Xiaohongshu ID from `references/brand-routing.md`.
- Slowly inspect visible note cards around the requested post-publication date range.
- Scroll gradually only as much as needed to reach the requested dates.
- Collect all visible official note links/cards in the requested date range for Xiaohongshu-primary brands. Open detail pages only as needed and only when safe.
- Record visible note title, visible copy, publication date, specific note URL, images/product clues, and source account name.
- Ask the user for screenshots, copied text, or note links when page text, full copy, date, or URL cannot be read.

## Prohibited Actions

- Do not read, export, save, or ask the user to paste Xiaohongshu Cookie values.
- Do not call undocumented Xiaohongshu APIs, sign request parameters, or use signature-generation tools.
- Do not use proxy pools, fingerprint spoofing, CAPTCHA-solving, or anti-bot bypass tools.
- Do not run high-frequency, parallel, or unattended scraping.
- Do not use headless Chrome as the primary path for Xiaohongshu account collection. Headless sessions usually lack the user's login state and tend to hit anti-bot or blank-page behavior.
- Do not continue after CAPTCHA, login-abnormality prompts, access-denied pages, repeated blank pages, or rate-limit behavior.

## Chrome DevTools Bootstrap

For Xiaohongshu-primary brands, establish browser control before public fallback:

1. Check whether a local DevTools endpoint is already available, for example `http://127.0.0.1:9222/json/version` or the browser-control tools available in the environment.
2. If a controllable Chrome tab already shows the official Xiaohongshu account page, use it.
3. If no endpoint is available and the user has not refused login/browser control, ask to open a dedicated Chrome window with a DevTools port. Prefer:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\open_xhs_chrome_devtools.ps1 -AccountUrl "https://www.xiaohongshu.com/user/profile/49314642944"
```

4. Tell the user to log in or scan the QR code inside that dedicated Chrome window, navigate to the official account page if needed, and reply when the page is visible.
5. After the user confirms, read `http://127.0.0.1:9222/json/list` or use the available browser-control tools to select the visible Xiaohongshu account tab.
6. If port `9222` is occupied, use another local port such as `9223` and keep the same port for all DevTools reads.
7. Prefer the script's dedicated temporary profile for account safety. Use the default Chrome profile only if the user explicitly asks and understands that DevTools can inspect the pages open in that Chrome profile.

Do not proceed to static HTML, headless Chrome, public search, Weibo fallback, or e-commerce fallback until this DevTools visible-browser path has either succeeded, been refused by the user, or hit a terminal block such as verification/login abnormality.

## Collection Order

For Xiaohongshu-primary brands, use this order:

1. Confirm the brand's official Xiaohongshu account from `references/brand-routing.md`.
2. Establish the Chrome DevTools visible-browser path above. If the user has not said they refuse login, ask once for this setup and wait for readiness.
3. Open or select the official account page and inspect the visible note list through the DevTools-controlled visible tab.
4. Slowly scroll to cover the requested publication dates. Stop once notes are clearly older than the requested start date, or when page limits prevent confident coverage.
5. Collect every visible official note link/card whose publication date falls inside the requested window. Keep title, visible date, note URL, card image/product clues, and account name for each card. Do not exclude date-window notes just because the card title looks like styling, celebrity, or campaign content.
6. Use title/date/image heuristics only to prioritize attention, not to discard unparsed date-window notes.
7. If a visible card has no explicit date, use surrounding list order and note ID timestamp only as preliminary filtering clues. Do not treat note ID timestamp as the final publication date when parser metadata can be obtained.
8. Open detail pages only when useful and safe. If note detail pages block full text but note links are available, `references/xhs-external-parser-mode.md` is the next required step before classification, screenshots, or title-only fallback. If XHS-Downloader is missing, guide the user to install it from `https://github.com/JoeanAmier/XHS-Downloader` or run `scripts/install_xhs_downloader.ps1` after approval.
9. Classify product launches and activities from parsed full text/date whenever link parsing succeeds. Title-only classification is a last fallback and must be marked as needing review with a coverage gap.
10. If full text/date/link still cannot be read after parser/export attempts, ask for a screenshot, copied text, or the note link.
11. Run required reverse backfill search with Xiaohongshu terms, but keep it low-frequency and public-search based.
12. Use Weibo/e-commerce only as corroboration, fallback evidence, or historical disproof unless the user overrides the primary platform.

## Candidate Heuristics

After collecting the date-window link pool, use these signals to prioritize parsing review and classification. Do not use them to exclude unparsed date-window notes.

- 新品, 上新, 新款, 全新, 发售, 开售, 上线, 现已登陆, COMING SOON, 即将上线.
- 联名, 合作, 携手, 限定, 共创.
- Product names, series names, item codes, color names, or obvious product-first visuals.
- Activity start/recruitment/registration words such as 报名, 招募, 预约, 开启, 开幕, 快闪, 展览, 社群, 赛事.

Skip or de-prioritize:

- ordinary styling, outfit, product recommendation, care guide, or how-to content without launch signals;
- celebrity/ambassador wearing posts without launch wording;
- recap/process/result/photo-dump content for activities.

For strict product-promotion brands in `references/brand-routing.md`, ordinary product-first Xiaohongshu notes still require explicit new-product language or in-account fuzzy-search evidence before inclusion.

## Safe Operating Limits

Use these as behavior limits unless the user explicitly accepts more risk:

- Work on 1-3 Xiaohongshu brands per run.
- Prefer date ranges of 7-14 days for a first pass.
- Avoid opening every detail page on an account page. Collecting all visible links/cards inside the requested date range is allowed and preferred for Xiaohongshu-primary brands.
- Stop after repeated page errors or if the page asks for verification.
- Record any unvisited date segment, unloaded note range, unreadable note, or unverified search path as a coverage gap.

## Fallback Inputs

If visible-browser collection fails or is incomplete, ask for the smallest useful fallback:

- account page screenshots around the requested date range;
- specific candidate note screenshots;
- copied note text plus visible publication date;
- a list of candidate note links;
- external tool export files such as CSV/JSON/TXT, only as user-provided input.

Treat fallback inputs as candidate evidence. When a specific note URL is missing, leave the link blank or mark the link gap instead of using the account homepage as the evidence link.

When the user wants to avoid screenshot/OCR and has note links, prefer the external parser/export workflow in `references/xhs-external-parser-mode.md`.

## Coverage Gap Wording

Use concise final-result notes such as:

- `覆盖缺口：小红书登录态可见页面仅能确认7.1-7.10部分笔记，7.11-7.15账号页未加载到，可能存在漏收。`
- `覆盖缺口：小红书笔记正文/链接无法从可见页面读取，已基于截图识别候选，需补单条笔记链接复核。`
- `覆盖缺口：小红书出现验证/登录异常，已停止该路径，改用公开搜索和用户提供材料。`
