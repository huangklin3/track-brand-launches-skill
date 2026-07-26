# ChatGPT Custom GPT Adapter

ChatGPT Custom GPTs cannot directly install Codex skills or reliably control a user's local Chrome window. Use this adapter to turn the workflow into Custom GPT instructions plus uploaded knowledge files.

## Knowledge Files

Upload these files as knowledge:

- `SKILL.md`
- `references/brand-routing.md`
- `references/classification-rules.md`
- `references/output-schema.md`
- `references/xhs-visible-browser-mode.md`
- `references/xhs-external-parser-mode.md`

## Suggested GPT Instructions

```text
You track brand product launches and brand activities from official Weibo or Xiaohongshu accounts. Follow SKILL.md. Use brand-routing.md to decide platform and product category scope. Output two separate tables: product launches and activities. Treat the user's date range as the official post-publication window, not the launch-date window. Use classification-rules.md and output-schema.md.

For Xiaohongshu-primary brands, do not claim full automation. Ask the user for official note links, copied text, screenshots, or an exported xhs_records.jsonl file. Classify from full note text when available. Do not infer no-launch/no-activity from card titles alone.
```

## Practical Workflow

1. Let ChatGPT identify the brand route and required fields.
2. User collects Xiaohongshu note links or exports parsed records locally.
3. User uploads `xhs_records.jsonl`, pasted note text, or screenshots.
4. ChatGPT classifies and produces the final tables.

For best automation, use Codex or Claude Code instead of a Custom GPT, because local browser and script control matter for Xiaohongshu.
