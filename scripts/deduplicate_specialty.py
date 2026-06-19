#!/usr/bin/env python3
"""清理 06-specialty 目录中与其他分类重复的文件。"""

import argparse
from pathlib import Path

DEFAULT_BASE_DIR = Path(__file__).resolve().parent.parent / "references"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Remove files from 06-specialty when they already exist in other categories.",
    )
    parser.add_argument(
        "--base-dir",
        default=str(DEFAULT_BASE_DIR),
        help="Reference root directory. Defaults to the skill's local references/ folder.",
    )
    parser.add_argument(
        "--specialty-dir",
        default="06-specialty",
        help="Name of the specialty subdirectory under the base directory.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report duplicate files without deleting them.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    base_dir = Path(args.base_dir).resolve()
    specialty_dir = base_dir / args.specialty_dir

    if not base_dir.exists():
        raise SystemExit(f"Base directory not found: {base_dir}")
    if not specialty_dir.exists():
        raise SystemExit(f"Specialty directory not found: {specialty_dir}")

    categorized_files = set()
    for category_dir in base_dir.iterdir():
        if category_dir.is_dir() and category_dir.name not in {args.specialty_dir, "07-patterns"}:
            for f in category_dir.glob("*.md"):
                categorized_files.add(f.name)

    print(f"其他分类中的文件数: {len(categorized_files)}")

    removed = 0
    kept = 0
    for f in specialty_dir.glob("*.md"):
        if f.name in categorized_files:
            if args.dry_run:
                print(f"DRY RUN: would remove {f.name}")
            else:
                f.unlink()
            removed += 1
        else:
            kept += 1

    label = "发现重复文件" if args.dry_run else "已删除重复文件"
    print(f"{label}: {removed}")
    print(f"保留文件: {kept}")

    remaining = list(specialty_dir.glob("*.md"))
    if not remaining and not args.dry_run:
        specialty_dir.rmdir()
        print(f"{args.specialty_dir} 目录已删除（为空）")
    else:
        print(f"{args.specialty_dir} 保留文件: {len(remaining)}")
        for f in remaining[:10]:
            print(f"  - {f.name}")
        if len(remaining) > 10:
            print(f"  ... 还有 {len(remaining) - 10} 个文件")


if __name__ == "__main__":
    main()
