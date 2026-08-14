#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path


def validate(records):
    errors = []
    seen_times = {}
    for index, record in enumerate(records, 1):
        label = f"record {index}"
        title = str(record.get("title", "")).strip()
        if not title:
            errors.append(f"{label}: missing title")
        elif len(title) > 20:
            errors.append(f"{label}: title exceeds 20 characters")
        for field in ("image_prompt", "caption", "publish_at"):
            if not str(record.get(field, "")).strip():
                errors.append(f"{label}: missing {field}")
        topics = record.get("topics", [])
        if not isinstance(topics, list) or not 5 <= len(topics) <= 8:
            errors.append(f"{label}: topics must contain 5-8 items")
        if len(set(topics)) != len(topics):
            errors.append(f"{label}: duplicate topics")
        publish_at = record.get("publish_at")
        try:
            datetime.strptime(publish_at, "%Y-%m-%d %H:%M")
        except (TypeError, ValueError):
            errors.append(f"{label}: publish_at must use YYYY-MM-DD HH:MM")
        if publish_at in seen_times:
            errors.append(f"{label}: duplicate publish time with record {seen_times[publish_at]}")
        seen_times[publish_at] = index
        if record.get("status") in {"scheduled", "published"}:
            for field in ("topic_selection_verified", "original_declaration", "ai_content_declaration"):
                if record.get(field) is not True:
                    errors.append(f"{label}: {field} must be true for {record.get('status')}")
    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate Xiaohongshu illustration content records")
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    records = json.loads(args.plan.read_text(encoding="utf-8-sig"))
    if isinstance(records, dict):
        records = records.get("records", [])
    if not isinstance(records, list):
        raise SystemExit("Plan must be a list or an object containing records")
    errors = validate(records)
    if errors:
        print("VALIDATION FAILED")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"VALIDATION PASSED: {len(records)} records")
    return 0


if __name__ == "__main__":
    sys.exit(main())

