# Generic AI Adapter

Use this adapter for AI platforms that can read files but cannot install Codex skills.

## Minimal Context To Give The AI

Ask the AI to read:

- `SKILL.md`
- `references/brand-routing.md`
- `references/classification-rules.md`
- `references/output-schema.md`

For Xiaohongshu-primary brands, also provide:

- `references/xhs-visible-browser-mode.md`
- `references/xhs-external-parser-mode.md`

## Suggested Prompt

```text
Use the files in this repository as a workflow package. Track the requested brand's official posts over the requested publication-date range. Produce separate product-launch and activity tables. Follow the output schema exactly. For Xiaohongshu, only classify from full note text or parsed records when possible; title-only classification is a last fallback and must be marked as needing review.
```

## Manual Xiaohongshu Path

If the AI cannot control local tools:

1. User opens the official Xiaohongshu account page.
2. User collects all visible official note links/cards in the requested date range.
3. User runs XHS-Downloader locally or asks a local coding assistant to run `scripts/xhs_downloader_extract.py`.
4. User gives the AI the resulting JSONL/text.
5. AI classifies from the parsed records.
