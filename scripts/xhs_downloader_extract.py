#!/usr/bin/env python3
"""Extract Xiaohongshu note metadata via a local XHS-Downloader checkout."""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
from pathlib import Path
from typing import Any


URL_RE = re.compile(r"https?://[^\s\"'<>]+")


def read_links(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8-sig", errors="ignore")
    seen: set[str] = set()
    links: list[str] = []
    for match in URL_RE.finditer(text):
        url = match.group(0).strip()
        if url not in seen:
            seen.add(url)
            links.append(url)
    return links


def clean(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def pick(mapping: dict[str, Any], names: list[str]) -> str:
    lowered = {str(key).strip().lower(): value for key, value in mapping.items()}
    for name in names:
        if name.lower() in lowered:
            return clean(lowered[name.lower()])
    return ""


def find_tool_dir(value: str = "") -> Path:
    candidates: list[Path] = []
    if value:
        candidates.append(Path(value))

    cwd = Path.cwd()
    script_dir = Path(__file__).resolve().parent
    candidates.extend(
        [
            cwd / "xhs-downloader-tool",
            cwd.parent / "xhs-downloader-tool",
            script_dir.parent / "xhs-downloader-tool",
            script_dir.parent.parent / "xhs-downloader-tool",
        ]
    )

    seen: list[Path] = []
    for candidate in candidates:
        resolved = candidate.expanduser().resolve()
        if resolved in seen:
            continue
        seen.append(resolved)
        if (resolved / "source").is_dir():
            return resolved

    searched = ", ".join(str(path) for path in seen)
    raise SystemExit(
        "XHS-Downloader source directory not found. "
        "Pass --tool-dir or place the checkout at ./xhs-downloader-tool. "
        f"Searched: {searched}"
    )


def collect_images(mapping: dict[str, Any]) -> list[str]:
    for key in ("下载地址", "images", "image_urls", "image", "图片", "图片链接"):
        value = mapping.get(key)
        if isinstance(value, list):
            return [clean(item) for item in value if clean(item)]
        if isinstance(value, str) and value.strip():
            return [part.strip() for part in re.split(r"[,;\n ]+", value) if part.strip().startswith("http")]
    return []


def normalize(source_url: str, raw_item: Any, error: str = "", source_file: str = "") -> dict[str, Any]:
    item = raw_item if isinstance(raw_item, dict) else {}
    title = pick(item, ["作品标题", "title", "note_title", "标题"])
    description = pick(item, ["作品描述", "desc", "description", "content", "正文", "文案", "内容"])
    publish_date = pick(item, ["发布时间", "publish_date", "date", "time", "发布日期", "日期"])
    author = pick(item, ["作者昵称", "author", "nickname", "user", "account", "作者", "账号", "昵称"])
    url = pick(item, ["作品链接", "url", "link", "note_url", "笔记链接", "链接"]) or source_url
    return {
        "source_file": source_file,
        "url": url,
        "title": title,
        "author": author,
        "publish_date": publish_date,
        "content": description,
        "images": collect_images(item),
        "raw": raw_item,
        "error": error,
    }


async def run_extract(args: argparse.Namespace) -> list[dict[str, Any]]:
    tool_dir = find_tool_dir(args.tool_dir)
    sys.path.insert(0, str(tool_dir))
    from source import XHS  # type: ignore

    links_path = Path(args.links).resolve()
    source_file = str(links_path)
    links = read_links(links_path)
    records: list[dict[str, Any]] = []
    work_path = str(Path(args.work_path).resolve()) if args.work_path else str((tool_dir / "Volume").resolve())

    async with XHS(
        work_path=work_path,
        folder_name=args.folder_name,
        cookie="",
        proxy=None,
        timeout=args.timeout,
        max_retry=args.max_retry,
        record_data=False,
        image_download=False,
        video_download=False,
        live_download=False,
        download_record=False,
        author_archive=False,
        write_mtime=False,
        language=args.language,
    ) as xhs:
        for url in links:
            try:
                result = await xhs.extract(url, download=False, data=True)
            except Exception as exc:  # Keep the failed link auditable.
                records.append(normalize(url, {}, str(exc), source_file))
                continue
            if not result:
                records.append(normalize(url, {}, "empty_result", source_file))
                continue
            for item in result:
                records.append(normalize(url, item, source_file=source_file))
    return records


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Use a local XHS-Downloader checkout to extract known note-link metadata as JSONL."
    )
    parser.add_argument(
        "--tool-dir",
        default="",
        help="Path to the local XHS-Downloader checkout. Defaults to ./xhs-downloader-tool or ../xhs-downloader-tool.",
    )
    parser.add_argument("--links", required=True, help="TXT/CSV file containing Xiaohongshu note links.")
    parser.add_argument("--output", "-o", required=True, help="Output JSONL path.")
    parser.add_argument("--work-path", default="", help="Temporary XHS-Downloader work path.")
    parser.add_argument("--folder-name", default="Download", help="XHS-Downloader folder name.")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds.")
    parser.add_argument("--max-retry", type=int, default=1, help="Max retry count per request.")
    parser.add_argument("--language", choices=["zh_CN", "en_US"], default="zh_CN")
    args = parser.parse_args()

    records = asyncio.run(run_extract(args))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Extracted {len(records)} record(s) to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
