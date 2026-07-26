# Classification Rules

## Source Priority

Use the brand's configured primary platform from `references/brand-routing.md` before applying source priority. The primary platform is Weibo for some brands and Xiaohongshu for others.

Use this priority when sources conflict:

1. Brand official account post/note on the configured primary platform with explicit launch language.
2. Brand official site, official store, or official marketplace page.
3. Earlier posts/notes from the same brand official account on the primary platform.
4. Brand official account post/note on the secondary platform.
5. Xiaohongshu or Weibo posts from KOL, KOC, or consumers.
6. E-commerce listing dates and consumer review dates.

Treat secondary-platform, KOL/KOC, consumer, and e-commerce evidence as corroboration or disproof. Do not use them alone to declare a product an official launch unless the user explicitly accepts looser evidence.

Filter product launches to the configured product-category scope. Exclude out-of-scope shoes, apparel, bags, accessories, or styling posts unless the user explicitly expands the scope for that run.

Apply brand-specific account and classification notes from `references/brand-routing.md` before using generic weak-signal rules.

## Platform Access And Coverage Gaps

First try collection through a logged-in browser session on the configured primary platform unless the conversation context shows the user has already refused login for this task. For Xiaohongshu-primary brands, use `references/xhs-visible-browser-mode.md` and keep collection to visible browser actions. If login is needed and has not been refused, ask once for the user to log in to the target platform in Chrome or the selected browser and confirm readiness. If the user refuses, says to skip login, or has already refused login, skip further login prompts for that task and proceed with public aggregation/search.

Use `sina.cn/media/{uid}` and similar aggregation pages only as initial seed lists for Weibo. Never treat them as full official timelines or as proof that missing dates had no posts. For Xiaohongshu, use visible official account notes and search-result pages as seed lists; do not treat search ranking or visible note cards as complete account coverage.

For Xiaohongshu-primary brands, collect all visible official note links/cards in the requested date window before classification. If note links exist and XHS-Downloader or a normalized external parser is available, parse those links and classify from parsed full text and publish dates. Card titles, account-page snippets, and note ID timestamps are seed metadata only; they cannot support a final "no launch/no activity" conclusion when full-text parsing was available but skipped.

Prefer browser-visible pages, specific post pages, and public search/index results over unofficial direct API requests. Use Weibo mobile/API requests only as a one-shot fallback when they are necessary to fill a concrete coverage gap. Do not use Xiaohongshu Cookie/API/signature/proxy tools inside this skill; consume their user-provided exports only when the user supplies files or links.

Treat any of these as a terminal block for the same access path in the current session:

- Weibo `432`
- Xiaohongshu login wall or anti-bot page
- captcha
- login wall
- rate limit
- repeated empty/error response from the same endpoint

After one terminal block, stop retrying the same API/access path or visible-browser path. Do not keep changing user agents, referers, or request headers. Do not repeatedly request approval to retry the same blocked API. Continue with available public-index/browser-visible evidence, screenshots, copied text, candidate links, or user-provided export files.

Record missing dates and blocked platform paths as coverage gaps rather than conclusions. Use concise wording such as: `覆盖缺口：7.18-7.19 未能通过公开索引/可见页面全量确认，可能存在漏收。`

## Reverse Backfill Search

Before final output, run reverse backfill search to reduce missed posts. This is mandatory even when the aggregation page produced candidates.

Use queries combining:

- brand name
- Chinese and English brand aliases, when known or discoverable
- each individual date in the tracking period
- launch keywords
- primary platform terms when useful, such as 小红书, XHS, 笔记, 微博, or Weibo

Required launch keywords include at least:

- 联名
- 合作
- 上新
- 新款
- 新品
- 即将上线
- 上线
- 发售
- COMING SOON

Execute at least one public search for each date in the tracking period. If a discovered official single post was not found in the logged-in or aggregation seed list, add it to the candidate pool and classify it using the same launch/activity rules before final output.

For Xiaohongshu-primary brands, at least one daily backfill search should target Xiaohongshu-visible results or include 小红书/XHS in the query when direct Xiaohongshu search is blocked.

If a date, alias, keyword path, platform path, or search engine path cannot be checked, mention it in coverage gaps. Do not silently omit the reverse-search step.

If reverse backfill discovers additional Xiaohongshu official note links inside the date window, add them to the same link pool and parse them before final classification whenever the parser path is available.

## Result Separation

Always split findings into two result sets:

- Product launches: new products, new product series, limited releases, new colorways when accepted by the user, collaboration products, preorder/on-sale announcements, and launch posts.
- Activities: new store openings, new spokesperson or ambassador announcements, pop-ups, exhibitions, races or sports events, community events, online events, and other named brand activities.

Do not mix activity rows into the launch table. If a single official post contains both a launch and an activity, create one launch row and one activity row with the same specific post URL where appropriate.

Use specific post URLs for both tables. Do not use an official account homepage URL as `launch_source_link`, `activity_link`, or any equivalent result link.

## Strong Launch Signals

Classify as high confidence when an official post in the target range contains clear launch language and concrete product evidence.

Strong Chinese signals include:

- 上新
- 新品上市
- 新品首发
- 首发
- 发售
- 开售
- 正式上市
- 全新上市
- 上架
- 新品登场
- 预售开启
- 限量发售
- 今日开卖

Concrete product evidence can be product name, series name, SKU/item code, shade/color number, package image, purchase link, release calendar, or explicit "available from" time.

## Weak Signals

Classify as medium confidence until corroborated:

- 新, 全新, 新款, 新系列, 新色, 焕新, 升级, 新成员
- Launch-like image text with vague caption.
- A campaign post that mentions a product without saying it is newly available.
- A teaser, countdown, or live-stream post that might precede launch.
- Official product-promotion posts centered on the product itself, even without explicit 全新/上新/发售 wording, when they include concrete product name, series, SKU/item code, product-focused visuals, selling points, or purchase-oriented wording.

For strict product-promotion brands listed in `references/brand-routing.md`, do not use the generic product-promotion rule by itself. Ordinary product introductions or recommendations should be excluded unless they include relatively explicit launch/new-product wording, or unless in-account Xiaohongshu fuzzy search suggests the product is appearing for the first time.

Do not use the product-promotion medium-confidence rule when the post is explicitly framed as celebrity/ambassador wearing content, such as 明星同款, 上身, 上脚, 身着, 穿着, 佩戴, or similar wording. Keep those excluded unless the post also has explicit launch/new-product wording.

For weak signals, search earlier official posts on the configured primary platform and relevant secondary platforms before deciding.

## Exclusion And Downgrade Signals

Downgrade or exclude when evidence indicates:

- 补货, 返场, 回归, 加量不加价, 热卖, 爆款, 经典款
- 抽奖, 福利, 买赠, 满减, 折扣, 直播间活动, 会员日
- 明星同款, 明星上身, 上脚, 身着, 穿着, 佩戴, 代言人上身, KOL种草, 使用教程, 妆教, 穿搭, 节日营销, unless the same post also clearly states launch/new-product wording.
- Old product with refreshed packaging but no explicit relaunch.
- Existing product in a new gift set or bundle, unless the bundle itself is the tracked launch.

If the user did not say new colorways count, label same-product new colorways as `review_needed` rather than confirmed new products.

## Date Precedence

The user's requested date range is the official media post publication window. It is not a launch-date filter. Include launch candidates announced by in-range posts even when the launch, preorder, or on-sale date is after the requested range.

Choose `launch_date` using this order:

1. Explicit official on-sale or launch date/time.
2. Official preorder date, with `launch_date_type = 预售`.
3. Official post publication date when the post clearly states a current launch/new product but gives no future launch/preorder/on-sale date. Use this for signals such as 上新, 新品, 全新, 现已登陆, 现已登录, 现已发布, 现已上线, 现已发售, or 现已开售. Format as `YYYY/M/D`, for example `2026/7/13`.
4. Leave `launch_date` blank only when the post is launch-like but does not clearly establish current availability or a concrete date.
5. External corroboration date only when official timing is missing; mark as review needed.

Do not silently convert teaser dates, live-stream dates, or campaign period dates into product launch dates.

## Collaboration Handling

Set `is_collab = yes` when official copy or product naming contains:

- 联名, 合作, 携手, 共创, 限定合作
- Brand x brand naming, IP or artist references, character names, museum/artwork/theme prototypes.

Use two separate concepts:

- `collab_partner`: the collaboration partner, IP, artwork, artist, celebrity, game, animation, museum, or cultural theme.
- `collab_base_product`: the non-collaboration base product/model/silhouette that the collaboration product modifies through color, pattern, material, graphics, or packaging.

Do not put the partner, artist, IP, or artwork into `collab_base_product`. For example, for `Vans x GUCCIMAZE` built on `LX Authentic 44`, set `collab_partner = GUCCIMAZE` and `collab_base_product = Vans LX Authentic 44`.

If a collaboration series contains multiple base products, split rows by base product when identifiable. If only part of the base product is confirmed, write only the confirmed part. Do not write filler phrases such as `具体基底型号未确认`. If no base product can be identified from official copy/images/search, leave `collab_base_product` blank and set `review_needed = yes`.

## E-Commerce Handling

For launch rows, fill e-commerce fields as follows:

- `ecommerce_listed`: `是` when a credible official store or major marketplace page is found for the exact product; `否` when checked and not found; blank when not checked or platform access is blocked.
- `ecommerce_link`: the exact product or official store listing URL when available, not a generic store homepage.

Use e-commerce evidence as listing corroboration. Do not let e-commerce availability override the official post publication window.

## Activity Handling

Create activity rows only for official posts that announce, start, recruit for, or invite participation in tracked activities. Do not treat every non-product campaign post as an activity.

Record these activity types:

- 新店开业
- 代言人, 品牌代言人, 品牌大使, 官宣代言人, new ambassador/spokesperson announcements
- 快闪, pop-up
- 展览, exhibition
- 赛事, race, match, competition, tournament
- 社群活动, club/community runs, workshops, meetups
- 线上活动, livestream activity, online challenge, digital campaign

For 赛事, 社群活动, 快闪, 展览, and 线上活动, require at least one of these signals:

- 活动开始, 正式开启, 开幕, 即将开启, 招募, 报名, 预约, 参与方式, 参与入口
- concrete time/place/route/session details
- invitation language such as 来现场, 加入, 参与, 报名, 预约, 打卡 when attached to the activity itself

For 新店开业 and 代言人, record the official announcement post. Do not require recruitment or participation wording.

Exclude:

- activity recap, results, process photos, photo dumps, aftermovies, highlights, award/results posts, and "现场回顾" style content
- ordinary seasonal campaigns, product styling posts, celebrity same-outfit posts, ambassador wearing/product seeding posts, and KOL/KOC content that does not announce a tracked activity
- posts that only show a spokesperson wearing a product or appearing at an event without announcing a new spokesperson relationship

After collecting candidates, deduplicate by activity name, city, time, and concrete event identity. Keep one row for each activity. Prefer the earliest official announcement/recruitment/start post with complete participation details. Drop later recap/process/result rows for the same activity.

If a relevant activity does not fit the allowed labels, assign a concise custom `activity_type` with `（存疑）`. Prefer the post's own naming when it has one.

For activity fields:

- `activity_name`: use the concrete name written in the post. If there is no formal name, use the shortest event phrase from the post.
- `activity_content`: copy the complete activity post copy directly. Do not rewrite, summarize, truncate, or interpret it.
- `activity_link`: use the specific official post URL.
- `city`: extract the city when stated; leave blank when the activity is online-only, national, or no city is given.

## Historical Search Strategy

For each medium-confidence candidate, try multiple keyword variants:

- Full product name.
- Short product name without brand prefix.
- Series name.
- SKU, item code, shade number, or color name.
- Collaboration partner plus product category.
- Visible packaging text from images.

Compare both text and images. An exact name match before the target period usually means not new. Similar packaging with a different shade/color can be a new colorway, not necessarily a new product.

## Accuracy Expectations

Use these as reporting guidance:

- Explicit official launch posts: high automation, usually high precision.
- Weak "new" language: moderate automation, requires review.
- Xiaohongshu and e-commerce history checks: useful but incomplete; report gaps.
- Image-based same-product/new-color judgment: helpful but should stay reviewable.
