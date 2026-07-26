# Brand Routing

Use this reference before collecting posts. Match brand names case-insensitively and normalize common spacing, punctuation, Chinese/English spelling, and abbreviations.

## Routing Rules

- If a brand matches the configured list, use its `primary_platform` and `product_scope` by default.
- If the user provides a different primary platform or product scope in the request, follow the user's explicit instruction for that run and mention the override briefly.
- If a brand is not configured and the user did not specify platform and product categories, ask:
  - Which platform should be primary: Weibo or Xiaohongshu?
  - Which product categories should be tracked?
- If the official account is unknown, identify the official account on the primary platform first. Prefer verified accounts, brand-site links, account profile consistency, pinned posts, and official marketplace cross-links.
- Once the user provides or confirms an official account, treat it as a candidate for future routing updates.

## Configured Brands

| canonical_brand | aliases | primary_platform | product_scope |
| --- | --- | --- | --- |
| Vans | vans, 范斯 | Weibo | shoes |
| Converse | converse, 匡威 | Weibo | shoes |
| adidas Originals | adidas originals, 三叶草, 阿迪达斯三叶草 | Weibo | shoes |
| Li-Ning | lining, li ning, 李宁 | Weibo | shoes |
| Nike | nike, 耐克 | Weibo | shoes |
| Jordan Brand | aj, air jordan, jordan, 乔丹, jordan brand | Weibo | shoes |
| New Balance | newbalance, new balance, nb | Weibo | shoes |
| The North Face | thenorthface, the north face, 北面 | Weibo | shoes, apparel |
| DESCENTE | descente, 迪桑特 | Weibo | shoes, apparel |
| KOLON SPORT | kolon, kolon sport, 可隆 | Weibo | shoes, apparel |
| Timberland | timberland, 添柏岚 | Weibo | shoes, apparel |
| Columbia | columbia, 哥伦比亚 | Weibo | shoes, apparel |
| Kipling | kipling, 凯浦林 | Weibo | bags |
| LeSportsac | lesportsac, 乐播诗 | Weibo | bags |
| Longchamp | longchamp, longshamp, 珑骧 | Weibo | bags |
| Tommy Hilfiger | tommy hilfiger, tommyhilfiger, tommy, 汤米希尔费格 | Xiaohongshu | shoes, apparel |
| icebreaker | icebreaker | Xiaohongshu | apparel |
| X-BIONIC | x-bionic, xbionic | Xiaohongshu | apparel |
| outopia | outopia | Xiaohongshu | apparel |
| Smartwool | smartwool | Xiaohongshu | apparel |
| sn | sn | Xiaohongshu | apparel |

## Platform Priority

### Weibo-Primary Brands

Use official Weibo posts as the main launch/activity evidence. Use Xiaohongshu, e-commerce listings, and search results for corroboration, historical disproof, image comparison, and missed-post discovery.

For product launches, ignore out-of-scope categories:

- `shoes`: footwear only. Exclude apparel, accessories, bags, and ordinary outfit/styling posts unless they are directly tied to an in-scope footwear launch.
- `shoes, apparel`: footwear and clothing. Exclude bags/accessories unless the user explicitly expands the scope.
- `bags`: bags only. Exclude apparel, shoes, charms, accessories, and styling posts unless the bag launch is the post's product focus.

### Xiaohongshu-Primary Brands

Use official Xiaohongshu notes as the main launch/activity evidence. Start with logged-in visible-browser collection when available because Xiaohongshu public search and note pages may hide dates, links, or full copy. Follow `references/xhs-visible-browser-mode.md`.

Use Weibo and e-commerce only as corroboration or fallback evidence unless Xiaohongshu access is blocked. If the primary Xiaohongshu path is blocked and a clear official Weibo post exists, include it with a review reason noting that the primary-platform path was unavailable.

For daily reverse backfill, combine brand aliases, dates, launch keywords, and Xiaohongshu terms such as `小红书`, `XHS`, `笔记`, or `官方`.

Do not use Cookie/API/signature/proxy tools as the default Xiaohongshu collection path. Treat external Xiaohongshu tools only as user-provided export sources, such as link lists, CSV, JSON, TXT, or downloaded note folders.

## Account-Name Handling

The user does not need to provide exact official account names for configured brands. If the account is not already known in this file, resolve it during the run from the brand name and primary platform.

When the user later provides exact official accounts, add them to this file as optional account notes under this section instead of changing classification rules.

### Confirmed Official Accounts

Use these confirmed accounts before searching for account candidates. `primary` means start collection there. `supplement` means use as important corroboration, backfill, or fallback.

| canonical_brand | Weibo account | Weibo uid | Xiaohongshu account | Xiaohongshu ID | account role and notes |
| --- | --- | --- | --- | --- | --- |
| Vans | VansChina | 1658658821 | Vans爱好者 | vansfans | Weibo primary; Xiaohongshu is important supplement and cross-check. |
| Converse | CONVERSE中国 | 1764530915 |  |  | Weibo primary. |
| adidas Originals | adidasOriginals | 1759328987 |  |  | Weibo primary. |
| Li-Ning | 李宁官方微博 | 1716244511 |  |  | Weibo primary. |
| Nike | NIKE | 2188971353 |  |  | Weibo primary; use FLIGHTCLUB中文站网 on Weibo and FLIGHTCLUB中文站 on Xiaohongshu as fallback supplements only for products clearly stated to release in Mainland China. |
| Jordan Brand | FLIGHTCLUB中文站网 | 3558667400 | FLIGHTCLUB中文站 | 269997741 | Weibo primary; Xiaohongshu is important supplement and cross-check. |
| New Balance | NewBalance中国 | 1773525641 |  |  | Weibo primary. |
| The North Face | TheNorthFace | 1679387303 |  |  | Weibo primary. |
| DESCENTE | 迪桑特DESCENTE | 6166921562 |  |  | Weibo primary. |
| KOLON SPORT | KOLONSPORT可隆 | 2010873464 |  |  | Weibo primary. |
| Timberland | Timberland | 1977283792 |  |  | Weibo primary. |
| Columbia | Columbia | 2274552170 |  |  | Weibo primary. |
| Kipling | KIPLING | 1888078490 |  |  | Weibo primary; apply strict product-promotion handling. |
| LeSportsac | LeSportsac乐播诗 | 1858896774 |  |  | Weibo primary; apply strict product-promotion handling. |
| Longchamp | 珑骧Longchamp | 1820490254 |  |  | Weibo primary; apply strict product-promotion handling. |
| Tommy Hilfiger |  |  | TOMMY HILFIGER | 49314642944 | Xiaohongshu primary. |
| icebreaker |  |  | icebreaker | 49314836272 | Xiaohongshu primary; apply strict product-promotion handling. |
| X-BIONIC |  |  | X-BIONIC | 49321686289 | Xiaohongshu primary; apply strict product-promotion handling. |
| outopia |  |  | Outopia遨托邦 | 49314415474 | Xiaohongshu primary; apply strict product-promotion handling. |
| Smartwool |  |  | Smartwool | 27760848993 | Xiaohongshu primary; apply strict product-promotion handling. |
| sn |  |  | sn | 49328236748 | Xiaohongshu primary; apply strict product-promotion handling; short brand name has high search-collision risk, so prefer exact account-page collection and Xiaohongshu ID matching. |

## Brand-Specific Notes

### Important Supplement Accounts

- Vans: use Xiaohongshu `Vans爱好者` / `vansfans` as important supplement and cross-check.
- Jordan Brand/AJ: use Xiaohongshu `FLIGHTCLUB中文站` / `269997741` as important supplement and cross-check.
- Nike: use `FLIGHTCLUB中文站网` on Weibo and `FLIGHTCLUB中文站` on Xiaohongshu as fallback supplements only when a post clearly says the product releases in Mainland China. Do not let global-only or overseas release information create a China launch row.

### Strict Product-Promotion Handling

Apply stricter launch inclusion to these brands because their official accounts publish many ordinary product-introduction or recommendation posts:

- Kipling
- LeSportsac
- Longchamp
- icebreaker
- X-BIONIC
- outopia
- Smartwool
- sn

For these brands, do not classify an ordinary product introduction/recommendation post as a medium-confidence launch solely because it is product-focused. Include it only when:

- the post has relatively explicit launch/new-product wording such as 新品, 上新, 新款上市, 全新, 发售, 开售, 上线, 现已登陆, or equivalent; or
- the product is suspiciously new and an in-account Xiaohongshu fuzzy search of the product name/series suggests it is the first appearance before or inside the tracking period.

If the product is suspicious but not confirmed, keep it as medium confidence and write the fuzzy-search gap or ambiguity in `需复核原因`.
