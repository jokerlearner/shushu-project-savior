#!/usr/bin/env python3
"""Audit Markdown note visuals for image2 raster vs baoyu diagram mix."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
RASTER_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


def extract_markdown_images(markdown: str) -> list[dict[str, str]]:
    images: list[dict[str, str]] = []
    for match in IMAGE_RE.finditer(markdown):
        images.append(
            {
                "alt": match.group(1).strip(),
                "target": match.group(2).strip(),
            }
        )
    return images


def is_external_target(target: str) -> bool:
    parsed = urlparse(target)
    return parsed.scheme in {"http", "https", "data"}


def local_image_path(note_path: Path, target: str) -> Path:
    clean_target = unquote(target.split("#", 1)[0].split("?", 1)[0])
    return (note_path.parent / clean_target).resolve()


def baoyu_svg_candidates(image_path: Path) -> list[Path]:
    candidates = [image_path.with_suffix(".svg")]
    stem = image_path.stem
    if stem.endswith("@2x"):
        candidates.append(image_path.with_name(stem.removesuffix("@2x") + ".svg"))
    return candidates


def classify_image(note_path: Path, image: dict[str, str]) -> str:
    target = image["target"]
    if is_external_target(target):
        return "unknown_or_external"

    path = local_image_path(note_path, target)
    suffix = path.suffix.lower()
    if suffix == ".svg":
        return "baoyu_diagram" if path.exists() else "unknown_or_external"
    if suffix not in RASTER_EXTENSIONS:
        return "unknown_or_external"
    if not path.exists():
        return "unknown_or_external"
    if any(candidate.exists() for candidate in baoyu_svg_candidates(path)):
        return "baoyu_diagram"
    return "image2_raster"


def audit_note(
    note_path: str | Path,
    *,
    min_image2_ratio: float = 0.35,
    min_images_for_mix: int = 5,
) -> dict[str, object]:
    note = Path(note_path)
    markdown = note.read_text(encoding="utf-8")
    images = extract_markdown_images(markdown)
    classified = [
        {
            "alt": image["alt"],
            "target": image["target"],
            "kind": classify_image(note, image),
        }
        for image in images
    ]

    counts = {
        "image2_raster": 0,
        "baoyu_diagram": 0,
        "unknown_or_external": 0,
    }
    for image in classified:
        counts[image["kind"]] += 1

    classified_total = counts["image2_raster"] + counts["baoyu_diagram"]
    image2_ratio = (
        round(counts["image2_raster"] / classified_total, 4)
        if classified_total
        else 0.0
    )
    baoyu_ratio = (
        round(counts["baoyu_diagram"] / classified_total, 4)
        if classified_total
        else 0.0
    )

    warnings: list[str] = []
    if classified_total >= min_images_for_mix and image2_ratio < min_image2_ratio:
        warnings.append("image2_raster_ratio_below_target")

    return {
        "note_path": str(note),
        "total_markdown_images": len(images),
        "classified_local_images": classified_total,
        "image2_raster": counts["image2_raster"],
        "baoyu_diagram": counts["baoyu_diagram"],
        "unknown_or_external": counts["unknown_or_external"],
        "image2_raster_ratio": image2_ratio,
        "baoyu_diagram_ratio": baoyu_ratio,
        "min_image2_ratio": min_image2_ratio,
        "min_images_for_mix": min_images_for_mix,
        "warnings": warnings,
        "images": classified,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit a saved Markdown note's image2 raster vs baoyu diagram mix."
    )
    parser.add_argument("note", type=Path, help="Path to note.md")
    parser.add_argument("--min-image2-ratio", type=float, default=0.35)
    parser.add_argument("--min-images-for-mix", type=int, default=5)
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)

    report = audit_note(
        args.note,
        min_image2_ratio=args.min_image2_ratio,
        min_images_for_mix=args.min_images_for_mix,
    )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            "visual mix: "
            f"image2={report['image2_raster']} "
            f"baoyu={report['baoyu_diagram']} "
            f"unknown={report['unknown_or_external']} "
            f"image2_ratio={report['image2_raster_ratio']}"
        )
        if report["warnings"]:
            print("warnings: " + ", ".join(report["warnings"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
