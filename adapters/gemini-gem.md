# Gemini Gem Adapter

Gemini Gems can store repeated instructions, but they do not natively install Codex skills or run this repository's scripts.

## Files To Provide As Knowledge

- `SKILL.md`
- `references/brand-routing.md`
- `references/classification-rules.md`
- `references/output-schema.md`
- `references/xhs-visible-browser-mode.md`
- `references/xhs-external-parser-mode.md`

## Suggested Gem Instruction

```text
Track brand launches and activities from official social media accounts. Use SKILL.md as the source workflow. Use brand-routing.md for primary platform and product category scope. Split results into product-launch and activity tables. Treat the requested date range as the official post-publication window. For Xiaohongshu-primary brands, ask the user for note links, exported parser records, copied text, or screenshots; do not rely on card titles alone.
```

## Limitations

Gemini Gems usually cannot open a local Chrome DevTools window or run `xhs_downloader_extract.py` on the user's machine. Use them mainly for classification after the user provides note text, parsed JSONL, or screenshots.
