# Codex Adapter

Use this adapter when installing or running Track Brand Launches as a Codex skill.

## Install From GitHub

Ask Codex:

```text
Please install this Codex skill:
https://github.com/huangklin3/track-brand-launches-skill
```

If the skill lives in a subdirectory, provide that GitHub tree URL instead.

## Typical Prompt

```text
Use Track Brand Launches to record Tommy Hilfiger launches and activities from 2026-05-11 to 2026-05-17.
```

## Xiaohongshu Requirements

For Xiaohongshu-primary brands, Codex should:

1. Read `references/brand-routing.md`.
2. Read `references/xhs-visible-browser-mode.md`.
3. Establish a visible Chrome DevTools session before public-search fallback.
4. Collect all visible official note links/cards in the requested date range.
5. Run `scripts/xhs_downloader_extract.py` when XHS-Downloader is available.
6. Classify from parsed full text and publish date, not card titles alone.

Use `scripts/open_xhs_chrome_devtools.ps1` to open a dedicated Chrome window when needed.

## XHS-Downloader

Recommended checkout:

```text
https://github.com/JoeanAmier/XHS-Downloader
```

Recommended folder:

```text
./xhs-downloader-tool
```

The wrapper auto-detects `./xhs-downloader-tool` and `../xhs-downloader-tool`.
