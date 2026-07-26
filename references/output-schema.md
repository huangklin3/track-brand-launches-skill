# Output Schema

Use these schemas for CSV, spreadsheet, database, or strict Markdown output. Always output product launches and activities as two separate tables.

## Product Launch Table

Use this exact column order:

| tracking周期 | Brand | 发售时间 | Product Name | 是否联名款 | 联名款的原型产品 | 新品发布的渠道 | 新品发布的链接 | 电商平台是否上架 | 电商链接 | 置信度 | 需复核原因 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

- `tracking周期`: the user-requested official post-publication tracking period.
  - Format as `M.D-M.D`, for example `7.13-7.19`.
- `Brand`: brand name.
- `发售时间`: exact launch, preorder, or on-sale date when available. If no future date is stated but the post clearly says 上新/新品/全新 or uses 现已登陆/现已登录/现已发布/现已上线/现已发售/现已开售, use the post publication date. Format as `YYYY/M/D`, for example `2026/7/13`.
- `Product Name`: product, series, set, or campaign item name.
- `是否联名款`: `是`, `否`, or `不确定`.
- `联名款的原型产品`: non-collaboration base product/model/silhouette, such as `Vans LX Authentic 44`. If only part is confirmed, write only the confirmed part. Do not write filler phrases such as `具体基底型号未确认`; leave blank when no base product is identifiable.
- `新品发布的渠道`: the official media account name that first published the launch information, such as the brand official Weibo or Xiaohongshu account name.
- `新品发布的链接`: the specific official media post/note URL used as launch evidence. Do not put the account homepage URL here.
- `电商平台是否上架`: `是`, `否`, or blank when unknown/not checked/platform-blocked.
- `电商链接`: exact e-commerce product/listing URL when available; do not put a generic shop homepage.
- `置信度`: `high`, `medium`, or `low`.
- `需复核原因`: access gaps, medium-confidence product-promotion candidate without explicit launch wording, missing launch date, suspected old product/new colorway/restock, missing collaboration base product, or other ambiguity. Leave blank when no review is needed.
  - Include reverse-search or collection gaps when they affect the row, such as `7.18 public search checked but logged-in timeline unavailable`.

## Activity Table

Use this exact column order:

| tracking周期 | 品牌 | 活动名称 | 活动内容 | 活动类型 | 活动发布的链接 | 城市 |
| --- | --- | --- | --- | --- | --- | --- |

- `tracking周期`: the user-requested official post-publication tracking period.
  - Format as `M.D-M.D`, for example `7.13-7.19`.
- `品牌`: brand name.
- `活动名称`: the concrete activity name written in the post. If no formal name exists, use the shortest event phrase from the post.
- `活动内容`: copy the complete activity post copy directly. Do not rewrite, summarize, or truncate it.
- `活动类型`: default to 新店开业, 代言人, 快闪, 展览, 赛事, 社群活动, or 线上活动. Use a concise custom type with `（存疑）` when the activity seems relevant but does not fit these labels.
- `活动发布的链接`: the specific official activity post/note URL. Do not put the account homepage URL here.
- `城市`: city stated in the post; leave blank if online-only, national, or not stated.

Activity table rows must be limited to activity announcement/start/recruitment posts. For 赛事, 社群活动, 快闪, 展览, and 线上活动, exclude recap/process/result/photo posts and keep only one announcement/recruitment/start post per activity. 明星同款 and 代言人上身 posts are not activities.

## Confidence Labels

- `high`: Official account has explicit launch wording and concrete product/date evidence.
- `medium`: Candidate is plausible but requires historical or external corroboration.
- `low`: Evidence is weak, contradicted, blocked by access gaps, or likely a non-launch activity.

## Review Flags

Set `review_needed = yes` when:

- The product may be an old product, restock, bundle, or new colorway.
- The launch date might be a preorder, teaser, live-stream, or campaign date.
- A collaboration base product/model cannot be identified; keep `联名款的原型产品` blank instead of writing an uncertainty phrase in that field.
- Historical search was blocked or incomplete.
- Visual comparison is important but source images are unavailable or low quality.

In the user-facing launch table, express this as `需复核原因`; do not add a separate `review_needed` column unless the user asks for it.

## Coverage Gap Note

After the two result tables, include a concise coverage-gap note whenever any collection path is incomplete. Mention failed or skipped logged-in collection, aggregation-page limitations, unverified dates, blocked API paths, and reverse-backfill search paths that could not be checked.

Do not use missing aggregation results as evidence of no posts. State that `sina.cn/media/{uid}` and similar pages were only used as seed lists when applicable.
