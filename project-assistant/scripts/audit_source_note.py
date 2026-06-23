#!/usr/bin/env python3
"""Audit a saved Markdown source note against project-assistant standards."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


DEFAULT_THRESHOLDS = {
    "h2_min": 7,
    "h2_max": 10,
    "h3_min": 18,
    "paragraphs_min": 100,
    "paragraphs_max": 280,
    "images_min": 5,
    "code_blocks_min": 4,
    "code_blocks_max": 12,
    "table_lines_max": 8,
    "median_paragraph_chars_min": 35,
    "median_paragraph_chars_max": 75,
    "avg_paragraph_chars_min": 40,
    "avg_paragraph_chars_max": 80,
    "heading_quality_ratio_min": 0.65,
    "explained_image_ratio_min": 0.8,
    "closed_section_ratio_min": 0.7,
    "opening_questions_min": 3,
    "opening_tension_hits_min": 1,
    "comparison_section_ratio_min": 0.55,
}

HORIZONTAL_RULE_RE = re.compile(r"^\s{0,3}(?:-{3,}|\*{3,}|_{3,})\s*$")
MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")


def is_markdown_horizontal_rule(line: str) -> bool:
    return bool(HORIZONTAL_RULE_RE.match(line))


def normalize_markdown_inline_text(text: str) -> str:
    """Approximate rendered Markdown text for rhythm-oriented metrics."""
    return MARKDOWN_LINK_RE.sub(r"\1", text)

QUESTION_OR_MECHANISM_WORDS = [
    "?",
    "？",
    "为什么",
    "怎么",
    "如何",
    "到底",
    "什么",
    "先",
    "哪里",
    "谁",
    "哪",
    "机制",
    "流程",
    "路径",
    "边界",
    "取舍",
]

IMAGE_EXPLANATION_WORDS = [
    "这张图",
    "图里",
    "注意",
    "可以看到",
    "左边",
    "右边",
    "上面",
    "下面",
    "关键",
    "说明",
    "对应",
]

SECTION_CLOSURE_WORDS = [
    "所以",
    "这就是",
    "真正",
    "到这里",
    "回过头",
    "一句话",
    "总结",
    "核心",
    "关键",
    "答案",
    "设计点",
    "原则",
]

OPENING_TENSION_WORDS = [
    "困惑",
    "疑惑",
    "最容易",
    "误区",
    "直觉",
    "看起来",
    "不能算错",
    "但",
    "问题",
    "为什么",
    "真正",
    "值得",
]

COMPARISON_WORDS = [
    "如果",
    "如果只",
    "如果直接",
    "但",
    "而",
    "不是",
    "而是",
    "相比",
    "常见",
    "直觉",
    "误区",
    "问题是",
    "真正",
    "这个项目",
    "项目没有",
    "反过来",
    "取舍",
    "代价",
]

ORCHESTRATION_WORDS = [
    "Agent",
    "agent",
    "状态机",
    "编排",
    "workflow",
    "Workflow",
    "SSE",
    "phase",
    "阶段",
    "队列",
    "事件流",
    "调度",
    "路由",
]

FAILURE_BOUNDARY_GROUPS = {
    "failure_type": [
        "失败类型",
        "出错",
        "异常",
        "失败",
        "缺资料",
        "资料不够",
        "代码执行失败",
        "报告合成失败",
        "流式事件出错",
        "JSON 解析失败",
    ],
    "owner": [
        "责任 Agent",
        "责任模块",
        "责任方",
        "谁负责",
        "负责",
        "owner",
        "Owner",
    ],
    "recovery_path": [
        "恢复路径",
        "回到",
        "路由到",
        "fallback",
        "Fallback",
        "自修复",
        "补充搜索",
        "修订",
        "重试",
        "跳过",
    ],
    "user_visible_effect": [
        "前端表现",
        "用户看到",
        "用户侧",
        "前端",
        "SSE",
        "事件",
        "report_draft",
        "critic_feedback",
        "chart",
        "error",
    ],
}


def iter_non_code_lines(lines: list[str]) -> list[str]:
    result: list[str] = []
    in_code = False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            result.append(line)
    return result


def extract_paragraphs(lines: list[str]) -> list[str]:
    paragraphs: list[str] = []
    buf: list[str] = []
    in_code = False

    for line in lines:
        if line.startswith("```"):
            if buf:
                paragraphs.append(" ".join(buf).strip())
                buf = []
            in_code = not in_code
            continue
        if in_code:
            continue

        stripped = line.strip()
        if not stripped:
            if buf:
                paragraphs.append(" ".join(buf).strip())
                buf = []
            continue
        if is_markdown_horizontal_rule(stripped):
            if buf:
                paragraphs.append(" ".join(buf).strip())
                buf = []
            continue

        if (
            stripped.startswith("#")
            or stripped.startswith("![")
            or (stripped.startswith("|") and stripped.endswith("|"))
            or re.match(r"(?:[-*+] |\d+\. )", stripped)
        ):
            if buf:
                paragraphs.append(" ".join(buf).strip())
                buf = []
            continue

        buf.append(normalize_markdown_inline_text(stripped))

    if buf:
        paragraphs.append(" ".join(buf).strip())
    return paragraphs


def extract_blocks(lines: list[str]) -> list[str]:
    blocks: list[str] = []
    buf: list[str] = []
    in_code = False

    for line in lines:
        if line.startswith("```"):
            if buf and not in_code:
                blocks.append(normalize_markdown_inline_text("\n".join(buf).strip()))
                buf = []
            buf.append(line)
            in_code = not in_code
            if not in_code:
                blocks.append("\n".join(buf).strip())
                buf = []
            continue
        if in_code:
            buf.append(line)
            continue
        if not line.strip():
            if buf:
                blocks.append(normalize_markdown_inline_text("\n".join(buf).strip()))
                buf = []
        elif is_markdown_horizontal_rule(line):
            if buf:
                blocks.append(normalize_markdown_inline_text("\n".join(buf).strip()))
                buf = []
        else:
            buf.append(line)

    if buf:
        blocks.append(normalize_markdown_inline_text("\n".join(buf).strip()))
    return blocks


def contains_any(text: str, words: list[str]) -> bool:
    return any(word in text for word in words)


def count_hits(text: str, words: list[str]) -> int:
    return sum(text.count(word) for word in words)


def failure_boundary_group_hits(text: str) -> dict[str, bool]:
    return {
        group: contains_any(text, words)
        for group, words in FAILURE_BOUNDARY_GROUPS.items()
    }


def audit(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    non_code_lines = iter_non_code_lines(lines)
    blocks = extract_blocks(lines)

    h1 = sum(1 for line in non_code_lines if line.startswith("# "))
    h2 = sum(1 for line in non_code_lines if line.startswith("## "))
    h3 = sum(1 for line in non_code_lines if line.startswith("### "))
    headings = [
        block
        for block in blocks
        if block.startswith("## ") or block.startswith("### ")
    ]
    heading_quality = sum(
        1 for heading in headings if contains_any(heading, QUESTION_OR_MECHANISM_WORDS)
    )
    images = re.findall(r"^!\[[^\]]*\]\(([^)]+)\)", text, flags=re.MULTILINE)
    code_blocks = len(re.findall(r"^```", text, flags=re.MULTILINE)) // 2
    table_lines = sum(
        1
        for line in non_code_lines
        if line.strip().startswith("|") and line.strip().endswith("|")
    )
    list_items = sum(
        1 for line in non_code_lines if re.match(r"\s*(?:[-*+] |\d+\. )", line)
    )
    paragraphs = extract_paragraphs(lines)
    para_lengths = [len(paragraph) for paragraph in paragraphs]

    missing_images = [
        image for image in images if not (path.parent / image).exists()
    ]
    image_block_indexes = [
        index for index, block in enumerate(blocks) if block.startswith("![")
    ]
    explained_images = 0
    for index in image_block_indexes:
        nearby = " ".join(blocks[index + 1 : index + 3])
        if len(nearby) >= 35 and contains_any(nearby, IMAGE_EXPLANATION_WORDS):
            explained_images += 1

    h2_block_indexes = [
        index for index, block in enumerate(blocks) if block.startswith("## ")
    ]
    first_h2_index = h2_block_indexes[0] if h2_block_indexes else len(blocks)
    opening_text = " ".join(
        block
        for block in blocks[:first_h2_index]
        if not block.startswith("#")
        and not block.startswith("![")
        and not block.startswith("```")
    )
    opening_questions = opening_text.count("?") + opening_text.count("？")
    opening_tension_hits = count_hits(opening_text, OPENING_TENSION_WORDS)

    closed_sections = 0
    comparison_sections = 0
    for position, start_index in enumerate(h2_block_indexes):
        end_index = (
            h2_block_indexes[position + 1]
            if position + 1 < len(h2_block_indexes)
            else len(blocks)
        )
        tail_blocks = [
            block
            for block in blocks[max(start_index + 1, end_index - 4) : end_index]
            if not block.startswith("#")
            and not block.startswith("![")
            and not block.startswith("```")
        ]
        tail_text = " ".join(tail_blocks)
        if contains_any(tail_text, SECTION_CLOSURE_WORDS):
            closed_sections += 1
        section_text = " ".join(
            block
            for block in blocks[start_index + 1 : end_index]
            if not block.startswith("#")
            and not block.startswith("![")
            and not block.startswith("```")
        )
        if count_hits(section_text, COMPARISON_WORDS) >= 4:
            comparison_sections += 1

    orchestration_signal_hits = count_hits(text, ORCHESTRATION_WORDS)
    is_orchestration_heavy = orchestration_signal_hits >= 8
    failure_boundary_hits = failure_boundary_group_hits(text)
    failure_boundary_group_count = sum(
        1 for present in failure_boundary_hits.values() if present
    )
    failure_boundary_anchor = (
        "失败类型" in text
        and (
            "恢复路径" in text
            or "前端表现" in text
            or "用户可见" in text
            or "user-visible" in text
        )
    ) or "failure/boundary matrix" in text.lower()
    failure_boundary_coverage = (
        1.0
        if not is_orchestration_heavy
        else round(
            (failure_boundary_group_count + (1 if failure_boundary_anchor else 0)) / 5,
            2,
        )
    )

    metrics = {
        "h1": h1,
        "h2": h2,
        "h3": h3,
        "paragraphs": len(paragraphs),
        "images": len(images),
        "code_blocks": code_blocks,
        "table_lines": table_lines,
        "list_items": list_items,
        "avg_paragraph_chars": round(sum(para_lengths) / len(para_lengths), 1)
        if para_lengths
        else 0,
        "median_paragraph_chars": sorted(para_lengths)[len(para_lengths) // 2]
        if para_lengths
        else 0,
        "short_paragraphs_lt_80": sum(1 for length in para_lengths if length < 80),
        "long_paragraphs_gt_220": sum(1 for length in para_lengths if length > 220),
        "heading_quality": heading_quality,
        "heading_quality_ratio": round(heading_quality / len(headings), 2)
        if headings
        else 0,
        "explained_images": explained_images,
        "explained_image_ratio": round(explained_images / len(images), 2)
        if images
        else 0,
        "closed_sections": closed_sections,
        "closed_section_ratio": round(closed_sections / len(h2_block_indexes), 2)
        if h2_block_indexes
        else 0,
        "opening_questions": opening_questions,
        "opening_tension_hits": opening_tension_hits,
        "comparison_sections": comparison_sections,
        "comparison_section_ratio": round(
            comparison_sections / len(h2_block_indexes), 2
        )
        if h2_block_indexes
        else 0,
        "orchestration_signal_hits": orchestration_signal_hits,
        "orchestration_heavy": is_orchestration_heavy,
        "failure_boundary_groups": failure_boundary_hits,
        "failure_boundary_group_count": failure_boundary_group_count,
        "failure_boundary_anchor": failure_boundary_anchor,
        "failure_boundary_coverage": failure_boundary_coverage,
        "missing_images": missing_images,
    }

    thresholds = DEFAULT_THRESHOLDS
    checks = {
        "one_h1": h1 == 1,
        "h2_range": thresholds["h2_min"] <= h2 <= thresholds["h2_max"],
        "h3_min": h3 >= thresholds["h3_min"],
        "paragraphs_min": len(paragraphs) >= thresholds["paragraphs_min"],
        "paragraphs_max": len(paragraphs) <= thresholds["paragraphs_max"],
        "images_min": len(images) >= thresholds["images_min"],
        "code_blocks_range": thresholds["code_blocks_min"]
        <= code_blocks
        <= thresholds["code_blocks_max"],
        "median_paragraph_chars_range": thresholds["median_paragraph_chars_min"]
        <= metrics["median_paragraph_chars"]
        <= thresholds["median_paragraph_chars_max"],
        "avg_paragraph_chars_range": thresholds["avg_paragraph_chars_min"]
        <= metrics["avg_paragraph_chars"]
        <= thresholds["avg_paragraph_chars_max"],
        "heading_quality_ratio_min": metrics["heading_quality_ratio"]
        >= thresholds["heading_quality_ratio_min"],
        "explained_image_ratio_min": metrics["explained_image_ratio"]
        >= thresholds["explained_image_ratio_min"],
        "closed_section_ratio_min": metrics["closed_section_ratio"]
        >= thresholds["closed_section_ratio_min"],
        "opening_questions_min": metrics["opening_questions"]
        >= thresholds["opening_questions_min"],
        "opening_tension_hits_min": metrics["opening_tension_hits"]
        >= thresholds["opening_tension_hits_min"],
        "comparison_section_ratio_min": metrics["comparison_section_ratio"]
        >= thresholds["comparison_section_ratio_min"],
        "failure_boundary_coverage": (
            not is_orchestration_heavy
            or (failure_boundary_anchor and failure_boundary_group_count == 4)
        ),
        "prose_dominates_lists": len(paragraphs) > list_items,
        "table_lines_max": table_lines <= thresholds["table_lines_max"],
        "all_images_exist": not missing_images,
    }

    return {
        "path": str(path),
        "metrics": metrics,
        "checks": checks,
        "passed": all(checks.values()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", help="Path to the Markdown note to audit")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    path = Path(args.note)
    if not path.exists():
        print(f"note not found: {path}", file=sys.stderr)
        return 2

    result = audit(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["passed"] else "FAIL"
        print(f"{status}: {path}")
        for key, value in result["metrics"].items():
            print(f"- {key}: {value}")
        failed = [key for key, value in result["checks"].items() if not value]
        if failed:
            print("- failed_checks: " + ", ".join(failed))

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
