#!/usr/bin/env python3
"""Normalize Xiaohongshu external parser links/exports for launch tracking."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


URL_RE = re.compile(r"https?://[^\s\"'<>]+")
TEXT_EXTENSIONS = {".txt", ".md", ".csv", ".tsv", ".json", ".jsonl"}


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


def make_record(source: Path, raw: Any, fallback_text: str = "") -> dict[str, Any]:
    mapping = raw if isinstance(raw, dict) else {}
    text = fallback_text or (json.dumps(raw, ensure_ascii=False) if raw not in ({}, None, "") else "")
    url = pick(mapping, ["url", "link", "note_url", "note link", "笔记链接", "链接", "作品链接"])
    if not url:
        match = URL_RE.search(text)
        url = match.group(0) if match else ""

    images_value = pick(mapping, ["images", "image", "image_urls", "图片", "图片链接"])
    images: list[str] = []
    if isinstance(mapping.get("images"), list):
        images = [clean(item) for item in mapping["images"] if clean(item)]
    elif images_value:
        images = [part.strip() for part in re.split(r"[,;\n]", images_value) if part.strip()]

    return {
        "source_file": str(source),
        "url": url,
        "title": pick(mapping, ["title", "note_title", "标题", "作品标题"]),
        "author": pick(mapping, ["author", "nickname", "user", "account", "作者", "账号", "昵称"]),
        "publish_date": pick(mapping, ["publish_date", "date", "time", "发布时间", "发布日期", "日期"]),
        "content": pick(mapping, ["content", "desc", "description", "text", "正文", "文案", "内容"]),
        "images": images,
        "raw": raw if raw not in ({}, None, "") else fallback_text,
    }


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(item for item in path.rglob("*") if item.is_file() and item.suffix.lower() in TEXT_EXTENSIONS)
        elif path.is_file():
            files.append(path)
    return files


def read_json_records(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8-sig", errors="ignore").strip()
    if not text:
        return []
    if path.suffix.lower() == ".jsonl":
        return [json.loads(line) for line in text.splitlines() if line.strip()]
    data = json.loads(text)
    if isinstance(data, list):
        return [item if isinstance(item, dict) else {"value": item} for item in data]
    if isinstance(data, dict):
        for key in ("data", "items", "notes", "results", "records"):
            value = data.get(key)
            if isinstance(value, list):
                return [item if isinstance(item, dict) else {"value": item} for item in value]
        return [data]
    return [{"value": data}]


def read_csv_records(path: Path) -> list[dict[str, Any]]:
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    with path.open("r", encoding="utf-8-sig", newline="", errors="ignore") as handle:
        sample = handle.read(4096)
        handle.seek(0)
        if path.suffix.lower() == ".csv":
            try:
                delimiter = csv.Sniffer().sniff(sample).delimiter
            except csv.Error:
                delimiter = ","
        return [dict(row) for row in csv.DictReader(handle, delimiter=delimiter)]


def read_text_records(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
        line = line.strip()
        if not line:
            continue
        if URL_RE.search(line):
            records.append({"url": URL_RE.search(line).group(0), "content": line})
        else:
            records.append({"content": line})
    return records


def normalize(paths: list[Path]) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    for file_path in iter_files(paths):
        suffix = file_path.suffix.lower()
        try:
            if suffix in {".json", ".jsonl"}:
                records = read_json_records(file_path)
            elif suffix in {".csv", ".tsv"}:
                records = read_csv_records(file_path)
            else:
                records = read_text_records(file_path)
        except Exception as exc:  # Keep malformed exports auditable.
            records = [{"content": file_path.read_text(encoding="utf-8-sig", errors="ignore"), "parse_error": str(exc)}]
        for record in records:
            output.append(make_record(file_path, record))
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize Xiaohongshu parser exports or link lists into JSONL.")
    parser.add_argument("inputs", nargs="+", help="Input files or directories containing links/exports.")
    parser.add_argument("--output", "-o", required=True, help="Output JSONL path.")
    args = parser.parse_args()

    records = normalize([Path(value) for value in args.inputs])
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Normalized {len(records)} record(s) to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
