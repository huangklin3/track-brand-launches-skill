#!/usr/bin/env python3
"""Create CSV templates for brand launch and activity tracking."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


LAUNCH_HEADERS = [
    "tracking周期",
    "Brand",
    "发售时间",
    "Product Name",
    "是否联名款",
    "联名款的原型产品",
    "新品发布的渠道",
    "新品发布的链接",
    "电商平台是否上架",
    "电商链接",
    "置信度",
    "需复核原因",
]

ACTIVITY_HEADERS = [
    "tracking周期",
    "品牌",
    "活动名称",
    "活动内容",
    "活动类型",
    "活动发布的链接",
    "城市",
]


def format_tracking_period(value: str) -> str:
    """Convert a full date range into M.D-M.D when possible."""
    if not value:
        return ""

    already_short = re.fullmatch(r"\s*\d{1,2}\.\d{1,2}\s*[-至到]\s*\d{1,2}\.\d{1,2}\s*", value)
    if already_short:
        return re.sub(r"\s*(?:-|至|到)\s*", "-", value.strip())

    matches = re.findall(r"(?:19|20)\d{2}[-/.年](\d{1,2})[-/.月](\d{1,2})日?", value)
    if len(matches) >= 2:
        start_month, start_day = (int(part) for part in matches[0])
        end_month, end_day = (int(part) for part in matches[1])
        return f"{start_month}.{start_day}-{end_month}.{end_day}"

    return value


def write_csv(path: Path, headers: list[str], row: dict[str, str], include_row: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        if include_row:
            writer.writerow(row)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create CSV templates for official-Weibo launch and activity research."
    )
    parser.add_argument("output", help="Path to the CSV file to create, or output prefix with --kind both.")
    parser.add_argument(
        "--kind",
        choices=["launches", "activities", "both"],
        default="launches",
        help="Which template to create.",
    )
    parser.add_argument("--brand", default="", help="Brand name to prefill.")
    parser.add_argument("--account", default="", help="Official media account name to prefill.")
    parser.add_argument(
        "--date-range",
        default="",
        help="Official Weibo post-publication date range to prefill.",
    )
    args = parser.parse_args()

    output = Path(args.output)
    tracking_period = format_tracking_period(args.date_range)

    launch_row = {header: "" for header in LAUNCH_HEADERS}
    launch_row["tracking周期"] = tracking_period
    launch_row["Brand"] = args.brand
    launch_row["新品发布的渠道"] = args.account

    activity_row = {header: "" for header in ACTIVITY_HEADERS}
    activity_row["tracking周期"] = tracking_period
    activity_row["品牌"] = args.brand

    include_row = bool(args.brand or args.account or args.date_range)

    if args.kind == "launches":
        write_csv(output, LAUNCH_HEADERS, launch_row, include_row)
        print(f"Created launch tracker CSV: {output}")
    elif args.kind == "activities":
        write_csv(output, ACTIVITY_HEADERS, activity_row, include_row)
        print(f"Created activity tracker CSV: {output}")
    else:
        stem = output.with_suffix("")
        launch_output = stem.with_name(f"{stem.name}_launches.csv")
        activity_output = stem.with_name(f"{stem.name}_activities.csv")
        write_csv(launch_output, LAUNCH_HEADERS, launch_row, include_row)
        write_csv(activity_output, ACTIVITY_HEADERS, activity_row, include_row)
        print(f"Created launch tracker CSV: {launch_output}")
        print(f"Created activity tracker CSV: {activity_output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
