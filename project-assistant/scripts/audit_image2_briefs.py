#!/usr/bin/env python3
"""Audit image2 visual briefs for project learning notes."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import audit_visual_mix


REQUIRED_FIELDS = [
    "file",
    "reader_question",
    "title",
    "visual_metaphor",
    "narrative_template",
    "scene_props",
    "layout",
    "panels",
    "labels",
    "arrows_or_callouts",
    "source_anchors",
    "teaching_elements",
    "prompt",
    "negative_prompt",
    "forbidden",
]

STYLE_TERMS = [
    "2d",
    "hand-drawn",
    "sketch",
    "infographic",
    "white background",
    "paper background",
    "light background",
    "light-background",
    "educational infographic",
    "信息图",
    "手绘",
    "浅色",
    "白底",
]

STRUCTURE_TERMS = [
    "numbered",
    "panel",
    "panels",
    "lane",
    "lanes",
    "arrow",
    "arrows",
    "callout",
    "callouts",
    "highlight",
    "highlights",
    "brace",
    "before/after",
    "loop",
    "risk split",
    "tradeoff",
    "编号",
    "分区",
    "箭头",
    "标注",
    "高亮",
    "对比",
    "循环",
    "风险",
    "取舍",
]

METAPHOR_TERMS = [
    "toolbox",
    "door",
    "gate",
    "wall",
    "workbench",
    "post office",
    "production line",
    "ledger",
    "matrix",
    "traffic light",
    "ladder",
    "crowded desk",
    "handoff card",
    "routing sign",
    "review gate",
    "context wall",
    "工具箱",
    "三道门",
    "门",
    "闸门",
    "隔离墙",
    "工作台",
    "邮局",
    "生产线",
    "账本",
    "矩阵",
    "权限表",
    "红绿灯",
    "梯子",
    "拥挤桌面",
    "交接卡",
    "路由牌",
]

TEACHING_ELEMENT_TERMS = [
    "helper",
    "character",
    "teacher",
    "robot",
    "engineer",
    "sticky note",
    "speech bubble",
    "magnifier",
    "check mark",
    "red cross",
    "code window",
    "file tree",
    "lock",
    "warning sign",
    "checklist",
    "toolbox",
    "laptop",
    "chart card",
    "database",
    "doodle",
    "角色",
    "小助手",
    "机器人",
    "工程师",
    "便签",
    "气泡",
    "放大镜",
    "绿勾",
    "勾",
    "红叉",
    "代码窗口",
    "文件树",
    "锁",
    "警告",
    "检查清单",
    "工具箱",
    "笔记本",
    "图表卡",
    "数据库",
    "手绘",
]

FORBIDDEN_PROMPT_PATTERNS = [
    re.compile(pattern, re.IGNORECASE)
    for pattern in [
        r"\bcinematic\b",
        r"\b3d\b",
        r"\bgeneric robots?\b",
        r"\bglossy robots?\b",
        r"\bsci[- ]?fi\b",
        r"\bfuturistic\b",
        r"\bneon\b",
        r"glowing dashboards?",
        r"server racks?",
        r"floating documents?",
        r"电影感",
        r"机器人",
        r"科幻",
        r"赛博",
        r"霓虹",
        r"发光",
        r"漂浮文档",
        r"\bempty ppt\b",
        r"\bppt cards?\b",
        r"presentation cards?",
        r"空卡片",
        r"PPT\s*卡片",
    ]
]

NEGATIVE_REQUIRED_TERMS = [
    "3D",
    "sci-fi",
    "dashboard",
    "floating",
    "PPT",
    "watermark",
    "copied",
    "三维",
    "科幻",
    "仪表盘",
    "漂浮",
    "空卡片",
    "水印",
    "复制",
]


def normalize_target(target: str) -> str:
    return unquote(target.split("#", 1)[0].split("?", 1)[0]).replace("\\", "/")


def load_manifest(path: Path) -> list[dict[str, object]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("image2_briefs", "briefs", "images"):
            value = data.get(key)
            if isinstance(value, list):
                return value
    raise ValueError(
        "image2 brief manifest must be a list or an object with image2_briefs/briefs/images"
    )


def as_text(value: object) -> str:
    if isinstance(value, list):
        return " ".join(str(item) for item in value)
    if value is None:
        return ""
    return str(value)


def as_list(value: object) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [part.strip() for part in re.split(r"[,;，；\n]", value) if part.strip()]
    return []


def has_project_anchor(brief: dict[str, object]) -> bool:
    text = as_text(brief.get("source_anchors")) + " " + as_text(brief.get("labels"))
    return bool(
        re.search(r"[/\\.]|[A-Za-z_][A-Za-z0-9_]*\(\)|[A-Z][a-z]+[A-Z][A-Za-z]+|_[A-Za-z0-9]+", text)
    )


def term_hits(text: str, terms: list[str]) -> list[str]:
    lower = text.lower()
    return [term for term in terms if term.lower() in lower]


def forbidden_hits(text: str) -> list[str]:
    hits: list[str] = []
    for pattern in FORBIDDEN_PROMPT_PATTERNS:
        match = pattern.search(text)
        if match:
            hits.append(match.group(0))
    return sorted(set(hits), key=str.lower)


def has_any_term(text: str, terms: list[str]) -> bool:
    return bool(term_hits(text, terms))


def audit_brief(
    target: str,
    brief: dict[str, object] | None,
    *,
    min_labels: int,
) -> list[str]:
    issues: list[str] = []
    if brief is None:
        return ["missing_brief"]

    for field in REQUIRED_FIELDS:
        value = brief.get(field)
        if value is None or not as_text(value).strip():
            issues.append(f"missing_field:{field}")

    labels = as_list(brief.get("labels"))
    if len(labels) < min_labels:
        issues.append(f"insufficient_labels:{len(labels)}")

    panels = as_list(brief.get("panels"))
    if len(panels) < 2:
        issues.append(f"insufficient_panels:{len(panels)}")

    prompt = as_text(brief.get("prompt"))
    style_hits = term_hits(prompt, STYLE_TERMS)
    if len(style_hits) < 2:
        issues.append("missing_light_infographic_style_terms")

    structure_hits = term_hits(prompt, STRUCTURE_TERMS)
    if len(structure_hits) < 2:
        issues.append("missing_information_structure_terms")

    metaphor_text = " ".join(
        [
            as_text(brief.get("visual_metaphor")),
            as_text(brief.get("narrative_template")),
            as_text(brief.get("layout")),
            prompt,
        ]
    )
    if not has_any_term(metaphor_text, METAPHOR_TERMS):
        issues.append("missing_concrete_visual_metaphor")

    teaching_text = " ".join(
        [
            as_text(brief.get("scene_props")),
            as_text(brief.get("teaching_elements")),
            prompt,
        ]
    )
    teaching_hits = term_hits(teaching_text, TEACHING_ELEMENT_TERMS)
    if len(teaching_hits) < 2:
        issues.append("missing_hand_drawn_teaching_elements")

    negative_text = as_text(brief.get("negative_prompt")) + " " + as_text(brief.get("forbidden"))
    if len(term_hits(negative_text, NEGATIVE_REQUIRED_TERMS)) < 3:
        issues.append("weak_negative_prompt")

    bad_terms = forbidden_hits(prompt)
    if bad_terms:
        issues.append("forbidden_generic_prompt_terms:" + ",".join(bad_terms))

    if not has_project_anchor(brief):
        issues.append("missing_project_source_anchor")

    file_value = normalize_target(as_text(brief.get("file")))
    if file_value and file_value != normalize_target(target):
        issues.append(f"file_mismatch:{file_value}")

    return issues


def audit_note(
    note_path: str | Path,
    *,
    manifest_path: str | Path | None = None,
    min_labels: int = 3,
) -> dict[str, object]:
    note = Path(note_path)
    mix_report = audit_visual_mix.audit_note(note)
    image2_targets = [
        normalize_target(image["target"])
        for image in mix_report["images"]
        if image["kind"] == "image2_raster"
    ]

    manifest = Path(manifest_path) if manifest_path else note.parent / "assets" / "image2-briefs.json"
    failures: list[dict[str, object]] = []
    warnings: list[str] = []

    if not image2_targets:
        return {
            "passed": True,
            "note_path": str(note),
            "manifest_path": str(manifest),
            "image2_targets": [],
            "brief_count": 0,
            "failures": [],
            "warnings": ["no_image2_raster_assets"],
        }

    if not manifest.exists():
        return {
            "passed": False,
            "note_path": str(note),
            "manifest_path": str(manifest),
            "image2_targets": image2_targets,
            "brief_count": 0,
            "failures": [{"target": "*", "issues": ["missing_manifest"]}],
            "warnings": warnings,
        }

    briefs = load_manifest(manifest)
    brief_by_file = {
        normalize_target(as_text(brief.get("file"))): brief
        for brief in briefs
        if isinstance(brief, dict)
    }

    for target in image2_targets:
        issues = audit_brief(target, brief_by_file.get(target), min_labels=min_labels)
        if issues:
            failures.append({"target": target, "issues": issues})

    extra_briefs = sorted(set(brief_by_file) - set(image2_targets))
    if extra_briefs:
        warnings.append("extra_briefs_not_referenced:" + ",".join(extra_briefs))

    return {
        "passed": not failures,
        "note_path": str(note),
        "manifest_path": str(manifest),
        "image2_targets": image2_targets,
        "brief_count": len(briefs),
        "failures": failures,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit image2 visual briefs for project learning notes."
    )
    parser.add_argument("note", type=Path, help="Path to note.md")
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--min-labels", type=int, default=3)
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)

    try:
        report = audit_note(args.note, manifest_path=args.manifest, min_labels=args.min_labels)
    except Exception as exc:  # pragma: no cover - CLI guard
        report = {
            "passed": False,
            "note_path": str(args.note),
            "manifest_path": str(args.manifest) if args.manifest else None,
            "failures": [{"target": "*", "issues": [f"manifest_error:{exc}"]}],
            "warnings": [],
        }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "passed" if report["passed"] else "failed"
        print(
            "image2 brief audit: "
            f"{status} image2={len(report.get('image2_targets', []))} "
            f"briefs={report.get('brief_count', 0)}"
        )
        for failure in report.get("failures", []):
            print(f"- {failure['target']}: {', '.join(failure['issues'])}")
        if report.get("warnings"):
            print("warnings: " + ", ".join(report["warnings"]))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
