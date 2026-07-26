# Xiaohongshu External Parser Mode

Use this reference when Xiaohongshu note links have been collected but the web detail page blocks full text, or when the user asks to use XHS-Downloader or another local/exported Xiaohongshu parser.

## Positioning

This mode parses known Xiaohongshu note links or user-provided export files. For Xiaohongshu-primary brands, when note links have been collected and a local parser is available, this mode is required before final classification. It should not become an account-page crawler and should not require the skill to store or handle user Cookies.

## Allowed Inputs

Accept any of these:

- a TXT file containing one Xiaohongshu note link per line;
- CSV/TSV/XLSX files containing note links, titles, dates, text, author, or image metadata;
- JSON/JSONL files exported by an external parser;
- an external parser output directory with text/JSON/CSV files;
- a user-provided local command path for XHS-Downloader or a similar parser.

## Prohibited Handling

- Do not ask the user to paste Cookie values.
- Do not save, export, or inspect browser Cookie stores.
- Do not configure proxy pools, signature bypass, fingerprint spoofing, or CAPTCHA-solving.
- Do not run high-frequency, unattended, or parallel parser jobs.
- Stop if the external parser asks for login verification, Cookie extraction, CAPTCHA, proxy configuration, or repeated retries.

## Preferred Workflow

1. Use Xiaohongshu visible-browser mode to collect all visible official note links/cards in the requested post-publication date range for Xiaohongshu-primary brands. This should usually start from a user-visible Chrome DevTools session, not static HTML, headless Chrome, or public search.
2. Save or ask the user to save the links as a simple TXT/CSV list.
3. If XHS-Downloader is available, use `scripts/xhs_downloader_extract.py` on the known links only before classifying. If the user has already said the tool is installed or the local checkout is visible in the workspace, do not ask again for permission unless the run would require Cookie, proxy, account verification, CAPTCHA, media download, or another riskier mode.
4. Prefer parser outputs that include note URL, title, author/account, publish date, full copy, images, and downloaded metadata.
5. Normalize other parser outputs with `scripts/xhs_external_parser_adapter.py` when useful.
6. Classify product launches and activities from full text, not title alone.
7. For parser failures, keep the note as a reviewable candidate or ask for copied text/screenshot for only those failed notes.
8. Do not produce a final "no launch/no activity" answer from card titles alone when collected links were not parsed. If title-only fallback is unavoidable, state it as incomplete coverage and mark relevant rows/review notes accordingly.

## XHS-Downloader Integration Guidance

Treat XHS-Downloader as a local dependency for parsing known links:

- Recommended repository: `https://github.com/JoeanAmier/XHS-Downloader`.
- Recommended local folder name: `xhs-downloader-tool`.
- If the user says it is installed, ask for its project directory, executable/script path, or output directory only when needed.
- If no path is known, first search these limited locations: the current workspace's `xhs-downloader-tool`, the parent workspace's `xhs-downloader-tool`, and any user-provided path. Do not search the whole disk.
- If the checkout is missing and the task is Xiaohongshu-primary, tell the user that full-text parsing needs a local XHS-Downloader checkout. Offer either manual installation or Codex-assisted installation.
- If the user wants Codex to download it, download only from `https://github.com/JoeanAmier/XHS-Downloader` or an official release mirror after explicit approval.
- Do not vendor the full XHS-Downloader project into this skill by default.
- Do not automatically enable Cookie/API/proxy/signature features. Use known note links as input and consume exported results.

Manual install example:

```powershell
git clone https://github.com/JoeanAmier/XHS-Downloader.git xhs-downloader-tool
cd xhs-downloader-tool
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Codex-assisted install example, after approval:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\install_xhs_downloader.ps1 -Destination xhs-downloader-tool
```

If installation is refused or unavailable, classify only from visible full text, copied text, screenshots, or user-provided exports. Do not treat unparsed card titles as enough for a final no-launch/no-activity conclusion.

## XHS-Downloader Wrapper

Use `scripts/xhs_downloader_extract.py` when a local XHS-Downloader checkout exists. The wrapper can auto-detect `./xhs-downloader-tool` or `../xhs-downloader-tool`; pass `--tool-dir` when the checkout is elsewhere.

Example:

```bash
python scripts/xhs_downloader_extract.py --links ./xhs_links.txt --output ./xhs_records.jsonl
python scripts/xhs_downloader_extract.py --tool-dir ./xhs-downloader-tool --links ./xhs_links.txt --output ./xhs_records.jsonl
```

The wrapper:

- imports the local XHS-Downloader `source.XHS` class;
- extracts known note links only;
- sets `download=False`, `record_data=False`, `download_record=False`;
- leaves Cookie and proxy blank;
- outputs JSONL records with normalized fields plus raw parser data.

Stop and ask the user before any run that would require Cookie, proxy, account verification, CAPTCHA, or media download.

When parser output includes publication date and full copy, use that metadata as the note text/date evidence. Keep the visible official account card/page as the account-authenticity evidence and use the specific note URL as the source link.

## Adapter Script

Use `scripts/xhs_external_parser_adapter.py` to normalize user-provided links or export files into JSONL records for classification.

The normalized JSONL fields are:

- `source_file`
- `url`
- `title`
- `author`
- `publish_date`
- `content`
- `images`
- `raw`

If only links are available, output link-only records and mark full-text parsing as a coverage gap.

## Coverage Gap Wording

Use concise notes such as:

- `覆盖缺口：小红书详情页网页端无法浏览，已基于账号页链接与外部解析结果分类；解析失败的笔记已标需复核。`
- `覆盖缺口：仅获得日期段内笔记链接，外部解析器未返回完整正文/发布日期，相关行保留为候选。`
- `覆盖缺口：用户未启用外部解析器，未走截图/OCR，活动内容无法完整复制。`
