#!/usr/bin/env python3
"""Summarize NF publicity flash TSV copied from Tencent Docs."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from datetime import date, timedelta
from io import StringIO


CLASS_COL = "宣传分类（固收+、ETF、主动权益）"
DATE_COL = "发布日期"
PRODUCT_COL = "产品"
PLATFORM_COL = "发送平台"


def parse_date(value: str) -> date | None:
    value = (value or "").strip()
    match = re.match(r"^(\d{4})[./-](\d{1,2})[./-](\d{1,2})$", value)
    if not match:
        return None
    y, m, d = (int(part) for part in match.groups())
    try:
        return date(y, m, d)
    except ValueError:
        return None


def fmt_date_cn(day: date) -> str:
    return f"{day.year}年{day.month}月{day.day}日"


def normalize_product_name(name: str) -> str:
    name = (name or "").strip()
    name = re.sub(r"\s+", "", name)
    name = re.sub(r"[（(][A-Z]?\s*类?[:：]?\d+[^）)]*[）)]", "", name)
    name = re.sub(r"[（(]\d{6}[）)]", "", name)
    name = name.replace("ETF南方", "").replace("南方ETF", "")
    name = name.replace(".SZ", "").replace(".SH", "")
    name = re.sub(r"\d{6}", "", name)
    name = name.strip("、,，;； ")
    return name or "相关产品"


def split_product_themes(name: str) -> list[str]:
    raw = (name or "").strip()
    parts = re.split(r"[、,，]|和|及", raw)
    cleaned = []
    for part in parts:
        part = normalize_product_name(part)
        if part and part not in cleaned:
            cleaned.append(part)
    return cleaned or [normalize_product_name(raw)]


def parse_rows(text: str) -> list[dict[str, str]]:
    text = text.strip("\ufeff\r\n ")
    if not text:
        return []
    reader = csv.DictReader(StringIO(text), delimiter="\t")
    return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


def platform_label(platform: str) -> str:
    platform = (platform or "").strip()
    if platform == "有连云":
        return "界面有连云"
    return platform


def top_labels(counter: Counter[str], limit: int) -> list[str]:
    labels = []
    for label, _ in counter.most_common():
        if not label or label in labels:
            continue
        labels.append(label)
        if len(labels) >= limit:
            break
    return labels


def summarize(rows: list[dict[str, str]], start: date, end: date) -> dict[str, object]:
    selected = []
    for row in rows:
        row_date = parse_date(row.get(DATE_COL, ""))
        if row_date and start <= row_date <= end:
            selected.append(row)

    product_rows = [
        row
        for row in selected
        if row.get(CLASS_COL, "").strip() in {"ETF", "主动权益"}
    ]
    etf_rows = [row for row in product_rows if row.get(CLASS_COL, "").strip() == "ETF"]
    active_rows = [
        row for row in product_rows if row.get(CLASS_COL, "").strip() == "主动权益"
    ]

    etf_themes: Counter[str] = Counter()
    for row in etf_rows:
        for theme in split_product_themes(row.get(PRODUCT_COL, "")):
            etf_themes[theme] += 1

    active_themes: Counter[str] = Counter()
    for row in active_rows:
        for theme in split_product_themes(row.get(PRODUCT_COL, "")):
            active_themes[theme] += 1

    platforms = Counter(platform_label(row.get(PLATFORM_COL, "")) for row in product_rows)
    platforms.pop("", None)

    excluded = len(selected) - len(product_rows)

    return {
        "selected": len(selected),
        "total": len(product_rows),
        "etf": len(etf_rows),
        "active": len(active_rows),
        "excluded": excluded,
        "etf_labels": top_labels(etf_themes, 5),
        "active_labels": top_labels(active_themes, 4),
        "platforms": top_labels(platforms, 6),
    }


def build_sentence(summary: dict[str, object], start: date, end: date) -> str:
    if start == end:
        prefix = f"{fmt_date_cn(start)}一共已发布{summary['total']}条产品宣发快讯"
    else:
        prefix = (
            f"{fmt_date_cn(start)}至{fmt_date_cn(end)}，"
            f"一共已发布{summary['total']}条产品宣发快讯"
        )

    etf = "、".join(summary["etf_labels"]) or "相关ETF产品"
    active = "、".join(summary["active_labels"]) or "相关主动权益产品"
    platforms = "、".join(summary["platforms"]) or "相关平台"

    return (
        f"{prefix}：（1）ETF类产品宣发快讯共{summary['etf']}条，"
        f"重点推广产品涵盖{etf}等。（2）主动权益类宣发快讯共{summary['active']}条，"
        f"重点推广产品涵盖{active}等。发布平台覆盖{platforms}等。"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", help="single target date, e.g. 2026-07-03")
    parser.add_argument(
        "--week-date",
        help=(
            "weekly report anchor date, e.g. 2026-07-10; "
            "the range is that week's Monday through this date"
        ),
    )
    parser.add_argument("--start-date", help="range start date, e.g. 2026-06-29")
    parser.add_argument("--end-date", help="range end date, e.g. 2026-07-09")
    parser.add_argument(
        "--show-note",
        action="store_true",
        help="print exclusion note when non-product rows exist",
    )
    return parser.parse_args()


def require_date(value: str | None, label: str) -> date:
    parsed = parse_date(value or "")
    if not parsed:
        raise SystemExit(f"Invalid {label}: {value!r}")
    return parsed


def main() -> int:
    args = parse_args()
    if args.date:
        start = end = require_date(args.date, "--date")
    elif args.week_date:
        end = require_date(args.week_date, "--week-date")
        start = end - timedelta(days=end.weekday())
    else:
        start = require_date(args.start_date, "--start-date")
        end = require_date(args.end_date, "--end-date")
    if start > end:
        raise SystemExit("--start-date must be before or equal to --end-date")

    text = sys.stdin.read()
    rows = parse_rows(text)
    if not rows:
        raise SystemExit("No TSV rows found on stdin.")

    missing = [col for col in (DATE_COL, PRODUCT_COL, CLASS_COL, PLATFORM_COL) if col not in rows[0]]
    if missing:
        raise SystemExit(f"Missing required columns: {', '.join(missing)}")

    summary = summarize(rows, start, end)
    print(build_sentence(summary, start, end))
    if args.show_note and summary["excluded"]:
        print(
            f"注：区间内共有{summary['selected']}条记录，其中{summary['excluded']}条"
            "未按产品宣发口径计入。"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
