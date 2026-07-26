# Track Brand Launches Skill

Track Brand Launches is a Codex skill for researching brand official Weibo and Xiaohongshu posts over a post-publication date range, then producing separate product-launch and activity tables.

The skill is optimized for Codex, but the core workflow can also be reused by other AI assistants as a guided SOP.

## What It Does

- Routes configured brands to their primary platform, either Weibo or Xiaohongshu.
- Tracks only the configured product categories for each brand.
- Separates product launches from brand activities.
- Records specific official post/note links instead of account homepages.
- Uses confidence labels and review reasons when evidence is incomplete.
- For Xiaohongshu-primary brands, prefers a logged-in visible Chrome page, collects note links, and then parses known links with XHS-Downloader when available.

## Repository Layout

- `SKILL.md`: Codex skill entry point.
- `references/`: classification rules, brand routing, output schema, and platform workflows.
- `scripts/`: helper scripts for CSV output, Xiaohongshu parsing, and Chrome DevTools setup.
- `adapters/`: platform-specific guidance for using the workflow outside Codex.

## Codex Installation

If this repository root contains `SKILL.md`, ask Codex:

```text
Please install this Codex skill:
https://github.com/huangklin3/track-brand-launches-skill
```

If the skill is placed in a subdirectory later, use the GitHub tree URL for that subdirectory.

Codex installs skills into:

- Windows: `C:\Users\<you>\.codex\skills\track-brand-launches`
- macOS/Linux: `~/.codex/skills/track-brand-launches`

The skill becomes available on the next turn after installation. Example:

```text
Use Track Brand Launches to record Tommy Hilfiger launches and activities from 2026-05-11 to 2026-05-17.
```

## Xiaohongshu Setup

Xiaohongshu pages often block full note details in normal web automation. For Xiaohongshu-primary brands, this skill uses a safer two-step path:

1. Open a user-visible Chrome window with a local DevTools port and log in or scan the QR code.
2. Collect known official note links, then parse those links with a local XHS-Downloader checkout.

This skill does not ask for Xiaohongshu Cookies and does not configure proxy pools, signature bypass, or CAPTCHA solving.

### Install XHS-Downloader

Recommended project:

- Repository: `https://github.com/JoeanAmier/XHS-Downloader`

Recommended local folder name:

```text
xhs-downloader-tool
```

Recommended placement:

- In the workspace where you run Codex, as `./xhs-downloader-tool`
- Or next to the skill/repo folder, as `../xhs-downloader-tool`

Example:

```powershell
git clone https://github.com/JoeanAmier/XHS-Downloader.git xhs-downloader-tool
cd xhs-downloader-tool
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The skill wrapper only parses known note links. It calls XHS-Downloader with media download and record writing disabled.

## Xiaohongshu Chrome Window

For Xiaohongshu-primary brands, Codex may guide you to run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\open_xhs_chrome_devtools.ps1 -AccountUrl "https://www.xiaohongshu.com/user/profile/49314642944"
```

Then log in or scan the QR code in that Chrome window and tell Codex when the official account page is visible.

## Using With Other AI Assistants

Other AI platforms usually cannot install a Codex skill directly. They can still use the workflow by reading:

- `adapters/claude-code.md`
- `adapters/chatgpt-gpt.md`
- `adapters/gemini-gem.md`
- `adapters/generic-ai.md`

In non-Codex platforms, expect more manual setup. The AI may need you to run scripts locally and paste/export intermediate files.

## Safety Notes

- Do not paste Xiaohongshu Cookies into an AI chat.
- Do not use proxy pools or signature-bypass tooling for this workflow.
- Keep Xiaohongshu ranges small, usually 7-14 days for a first pass.
- Treat parser failures and blocked pages as coverage gaps instead of negative evidence.
