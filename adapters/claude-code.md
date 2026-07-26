# Claude Code Adapter

Claude Code cannot install Codex skills directly, but it can use this repository as a local workflow package.

## Suggested Setup

1. Clone this repository.
2. Open the repository in Claude Code.
3. Ask Claude to read:
   - `SKILL.md`
   - `references/brand-routing.md`
   - `references/classification-rules.md`
   - `references/output-schema.md`
   - `references/xhs-visible-browser-mode.md` for Xiaohongshu-primary brands
   - `references/xhs-external-parser-mode.md` when Xiaohongshu note links are available

## Suggested Prompt

```text
Use the workflow in this repository to record Tommy Hilfiger launches and activities from 2026-05-11 to 2026-05-17. Follow SKILL.md and the relevant references. For Xiaohongshu-primary brands, collect official note links from a visible logged-in browser page first, then parse known links with scripts/xhs_downloader_extract.py when XHS-Downloader is available.
```

## Xiaohongshu Notes

Claude Code may need you to start Chrome manually:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\open_xhs_chrome_devtools.ps1 -AccountUrl "https://www.xiaohongshu.com/user/profile/49314642944"
```

If Claude Code cannot control or inspect Chrome, collect note links manually from the visible account page, save them to a text file, and ask it to run:

```powershell
python scripts\xhs_downloader_extract.py --links .\xhs_links.txt --output .\xhs_records.jsonl
```

Then have it classify from `xhs_records.jsonl`.
