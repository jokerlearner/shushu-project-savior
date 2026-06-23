#!/usr/bin/env python3
"""Profile and compare source-note structure without copying article prose."""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import urllib.request
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

try:
    import audit_source_note as audit
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import audit_source_note as audit


PROFILE_KEYS = [
    "h2",
    "h3",
    "h3_per_h2",
    "h3_section_ratio",
    "max_h3_per_h2",
    "h2_direct_h3_ratio",
    "thin_h2_lead_ratio",
    "h2_image_tail_ratio",
    "adjacent_image_pair_ratio",
    "short_image_followup_ratio",
    "numbered_h3_ratio",
    "question_heading_ratio",
    "heading_colon_ratio",
    "body_question_paragraph_ratio",
    "example_paragraph_ratio",
    "paragraphs",
    "long_paragraph_gt180_ratio",
    "short_paragraph_lt25_ratio",
    "compact_paragraph_lt35_ratio",
    "images",
    "paragraphs_per_image",
    "code_blocks",
    "code_explanation_ratio",
    "max_code_blocks_per_h2",
    "code_locator_comment_ratio",
    "list_items",
    "link_density",
    "max_links_per_h2",
    "strong_emphasis_count",
    "strong_emphasis_density",
    "strong_question_chain_count",
    "horizontal_rule_count",
    "opening_image_count",
    "opening_text_blocks_before_first_image",
    "opening_paragraphs_before_h2",
    "opening_link_density",
    "avg_paragraph_chars",
    "median_paragraph_chars",
    "heading_quality_ratio",
    "explained_image_ratio",
    "explicit_image_reference_ratio",
    "image_alt_prefix_ratio",
    "image_section_coverage",
    "image_rich_section_ratio",
    "dominant_image_count_section_ratio",
    "two_image_section_ratio",
    "closed_section_ratio",
    "opening_questions",
    "comparison_section_ratio",
    "reader_guidance_density",
    "reader_address_density",
    "reader_address_starter_ratio",
    "explicit_transition_density",
    "causal_marker_paragraph_ratio",
    "inline_code_density",
    "inline_code_repeat_extra_ratio",
    "ascii_identifier_density",
    "artifact_meta_signal_count",
]

HIGHER_IS_BETTER_KEYS = {
    "heading_quality_ratio",
    "explained_image_ratio",
    "image_section_coverage",
    "image_rich_section_ratio",
    "closed_section_ratio",
    "comparison_section_ratio",
    "opening_questions",
    "reader_guidance_density",
    "reader_address_density",
    "link_density",
    "code_explanation_ratio",
    "strong_emphasis_density",
    "short_paragraph_lt25_ratio",
    "compact_paragraph_lt35_ratio",
    "short_image_followup_ratio",
    "heading_colon_ratio",
    "body_question_paragraph_ratio",
    "example_paragraph_ratio",
}

STRICT_RANGE_KEYS = {
    "artifact_meta_signal_count",
    "horizontal_rule_count",
    "opening_image_count",
    "image_alt_prefix_ratio",
    "h2_direct_h3_ratio",
    "thin_h2_lead_ratio",
    "h2_image_tail_ratio",
    "adjacent_image_pair_ratio",
    "long_paragraph_gt180_ratio",
    "h3_section_ratio",
    "max_h3_per_h2",
    "code_locator_comment_ratio",
    "dominant_image_count_section_ratio",
    "two_image_section_ratio",
    "reader_address_starter_ratio",
    "causal_marker_paragraph_ratio",
}

BELOW_MEDIAN_WARNING_KEYS = {
    "opening_image_count": (
        "Opening visual depth is below the reference median; inspect whether "
        "the opening needs another original overview or concept visual."
    ),
    "opening_questions": (
        "Opening question chain is below the reference median; inspect whether "
        "the opening creates enough concrete curiosity before the first H2."
    ),
    "reader_guidance_density": (
        "Reader-facing turns are below the reference median; add real reasoning "
        "transitions where mechanisms change, without copying any author's voice."
    ),
    "reader_address_density": (
        "Direct reader-address turns are below the reference median; inspect "
        "whether the note still reads like a project report instead of guiding "
        "the reader through the source path. Add only natural 我们/你/读者 turns "
        "where a mechanism changes or a source detail needs orientation."
    ),
    "h3_per_h2": (
        "Subsection density is below the reference median; inspect whether broad "
        "H2 sections should be split into smaller mechanism questions with H3 "
        "headings."
    ),
    "link_density": (
        "Body link density is below the reference median; inspect whether key "
        "source files, local anchors, or supporting references should be linked "
        "instead of left as plain text. Add only useful evidence/navigation links, "
        "not decorative backlinks."
    ),
    "code_explanation_ratio": (
        "Code blocks are less consistently followed by nearby explanatory prose "
        "than the reference median; inspect whether snippets are being dropped "
        "in as evidence without immediately translating them into design meaning."
    ),
    "max_code_blocks_per_h2": (
        "The deepest source-backed H2 section has fewer code blocks than the "
        "reference median; inspect whether a key mechanism needs a more sustained "
        "source walk-through instead of evenly sprinkling snippets across sections."
    ),
    "code_locator_comment_ratio": (
        "Code snippets contain fewer first-line source locators than the reference "
        "median; inspect whether important snippets should begin with a compact "
        "file/path comment so readers can scan the evidence without backtracking."
    ),
    "strong_emphasis_density": (
        "Strong emphasis density is below the reference median; inspect whether "
        "key mechanisms, boundaries, state transitions, and takeaways need a "
        "stronger scanning layer without turning prose into decorative bolding."
    ),
    "short_paragraph_lt25_ratio": (
        "Short complete-turn paragraphs are below the reference median; inspect "
        "whether a few transition, boundary, or takeaway paragraphs can be "
        "tightened into standalone complete thoughts without fragmenting prose "
        "or inflating paragraph count."
    ),
    "compact_paragraph_lt35_ratio": (
        "Compact sub-35-character paragraphs are below the reference median; "
        "inspect whether real bridges, boundaries, or takeaways in the 35-50 "
        "character range can be tightened without creating slogan fragments."
    ),
    "short_image_followup_ratio": (
        "Short immediate image follow-up turns are below the reference median; "
        "inspect whether visuals can land with a compact mechanism takeaway "
        "before longer explanation continues."
    ),
    "heading_colon_ratio": (
        "Two-part heading rhythm is below the reference median; inspect whether "
        "some flat H2/H3 labels should become mechanism-bearing headings that "
        "bind a topic label to the question, path, boundary, or tradeoff being "
        "explained."
    ),
    "body_question_paragraph_ratio": (
        "Body question rhythm is below the reference median; inspect whether the "
        "article keeps asking concrete mechanism questions after the opening, "
        "instead of letting the body settle into report-style explanation."
    ),
    "example_paragraph_ratio": (
        "Example and analogy rhythm is below the reference median; inspect whether "
        "abstract mechanism sections need project-specific examples, scenarios, "
        "or analogies that reduce cognitive load without copying exemplar phrasing."
    ),
}

ABOVE_MEDIAN_WARNING_KEYS = {
    "inline_code_density": (
        "Inline code density is above the reference median; inspect whether "
        "decorative backticks can be removed while preserving decisive anchors."
    ),
    "inline_code_repeat_extra_ratio": (
        "Repeated inline-code anchors are above the reference median; inspect "
        "whether later mentions need backticks or can become prose after the "
        "first searchable source anchor."
    ),
    "ascii_identifier_density": (
        "ASCII/source identifier density is above the reference median; inspect "
        "whether prose paragraphs are carrying too many raw file, function, "
        "class, event, or field names. Keep decisive source anchors, but turn "
        "repeated or secondary identifiers into natural Chinese mechanism names "
        "where the source context is already clear."
    ),
    "strong_emphasis_count": (
        "Strong emphasis count is above the reference median; inspect whether "
        "decorative bold spans can be reduced while preserving real mechanism, "
        "boundary, and takeaway anchors."
    ),
    "strong_question_chain_count": (
        "Multiple-question bold spans are above the reference median; inspect "
        "whether question chains should stay in prose while only the mechanism "
        "anchor is emphasized."
    ),
    "explicit_transition_density": (
        "Explicit transition phrase density is above the reference median; inspect "
        "whether repeated phrases like 注意看, 真正关键, 到这里, or 换句话说 can "
        "be rewritten into more specific mechanism prose."
    ),
    "causal_marker_paragraph_ratio": (
        "Generic causal-marker paragraph ratio is above the reference median; "
        "inspect whether repeated 因为/所以/因此/关键是-style connectors are "
        "doing too much work. Rewrite some sentences into specific mechanism "
        "claims, state transitions, or source-backed consequences."
    ),
    "reader_address_starter_ratio": (
        "Too many prose paragraphs start with direct reader-address words such as "
        "你, 我们, or 读者. Inspect whether reader guidance has become a repeated "
        "paragraph-opening habit; rewrite some openings into concrete mechanism "
        "claims while preserving natural reader orientation."
    ),
    "paragraphs_per_image": (
        "Paragraphs per image is above the reference median; inspect whether the "
        "densest mechanism sections need additional original visuals that split "
        "real flow, state, ownership, failure, or tradeoff reasoning."
    ),
    "explicit_image_reference_ratio": (
        "Explicit image-reference phrasing is above the reference median; inspect "
        "whether repeated phrases like 'this diagram shows' can be rewritten into "
        "natural mechanism prose while keeping the image explanation useful."
    ),
    "numbered_h3_ratio": (
        "Numbered H3 headings are above the reference median; inspect whether "
        "subsections read like a report outline instead of natural mechanism "
        "questions or claims."
    ),
    "question_heading_ratio": (
        "Question-style heading ratio is above the reference median; inspect "
        "whether too many H2/H3 headings use 为什么/怎么/谁/是否-style prompts "
        "instead of mixing in concise mechanism, principle, or topic headings."
    ),
    "image_alt_prefix_ratio": (
        "Image alt text repeatedly starts with generic figure prefixes such as "
        "'图：'; rewrite alt text as direct visual descriptions instead of "
        "template-like labels."
    ),
    "opening_link_density": (
        "Opening link density is above the reference median; inspect whether the "
        "opening starts like a source index or table of contents before it has "
        "created reader tension."
    ),
    "opening_questions": (
        "Opening question count is above the reference median; inspect whether "
        "the opening has become a questionnaire instead of a guided tension "
        "chain. Convert redundant questions into claims or contrasts when the "
        "same curiosity is already established."
    ),
    "opening_text_blocks_before_first_image": (
        "The first opening visual appears later than the reference median; inspect "
        "whether an overview image should frame the question earlier instead of "
        "arriving after a long prose/list setup."
    ),
    "opening_paragraphs_before_h2": (
        "Opening prose paragraph count is above the reference median; inspect "
        "whether the opening has become a mini article before the first H2. "
        "Merge, tighten, or move redundant opening paragraphs without deleting "
        "reader tension."
    ),
    "h2_direct_h3_ratio": (
        "Some H2 sections jump directly into H3 subsections; inspect whether each "
        "major section needs a short prose lead-in before the local outline starts."
    ),
    "thin_h2_lead_ratio": (
        "Some H2 lead-in paragraphs are thinner than the reference median; inspect "
        "whether they merely say 'next' instead of reconnecting the section to "
        "the previous question and naming the local tension."
    ),
    "h2_image_tail_ratio": (
        "Some H2 sections end directly with an image; inspect whether the section "
        "needs a closing sentence after the visual so the reader is not dropped "
        "from a diagram into the next major section."
    ),
    "adjacent_image_pair_ratio": (
        "Some images are stacked without prose between them; inspect whether each "
        "visual should be separated by a real mechanism explanation so the reader "
        "does not skim past a diagram group as one undifferentiated block."
    ),
    "long_paragraph_gt180_ratio": (
        "Some paragraphs are longer than the reference range; inspect whether dense "
        "report-like blocks should be shortened or split into clearer reasoning "
        "turns without inflating the article."
    ),
    "dominant_image_count_section_ratio": (
        "Too many H2 sections have the same number of images; inspect whether the "
        "visual rhythm feels templated instead of driven by local mechanism depth."
    ),
    "image_rich_section_ratio": (
        "Too many H2 sections contain multiple images; inspect whether short "
        "closing, recap, interview-answer, or single-argument sections should keep "
        "only the strongest mechanism visual instead of receiving a default visual pair."
    ),
    "code_locator_comment_ratio": (
        "Code snippets contain more first-line source locators than the reference "
        "median; inspect whether locator comments have become a mechanical report "
        "style instead of being reserved for snippets that need scan-time file "
        "context."
    ),
}

READER_GUIDANCE_WORDS = [
    "你",
    "我们",
    "注意",
    "看一下",
    "想象",
    "问题来了",
    "真正",
    "关键",
    "到这里",
    "换句话说",
    "也就是说",
]

READER_ADDRESS_WORDS = [
    "你",
    "我们",
    "读者",
]

EXPLICIT_TRANSITION_PHRASES = [
    "注意看",
    "真正关键",
    "换句话说",
    "也就是说",
    "到这里",
    "问题来了",
    "你会发现",
    "你可能会问",
    "我们先",
    "我们可以",
    "这就是",
    "这说明",
]

CAUSAL_MARKER_WORDS = [
    "因为",
    "所以",
    "于是",
    "因此",
    "这就",
    "这也是",
    "关键是",
    "真正",
]

EXAMPLE_MARKER_WORDS = [
    "比如",
    "举个",
    "举例",
    "假设",
    "场景",
    "可以把",
    "你可以把",
    "理解成",
    "就像",
    "好比",
    "类比",
    "反过来想",
]

ARTIFACT_META_WORDS = [
    "源码索引",
    "自检",
    "自我审计",
    "这版笔记",
    "本版笔记",
    "学习笔记",
    "目标定义",
    "仿冒",
    "只复用",
    "reference-profile",
    "source-note-standard",
    "audit",
]

EXPLICIT_IMAGE_REFERENCE_WORDS = [
    "这张图",
    "这幅图",
    "图里",
    "上图",
    "下图",
    "从图",
    "图的",
    "图中",
]

NUMBERED_H3_RE = re.compile(
    r"^\s*(?:#{3}\s*)?(?:\d+(?:\.\d+)+|[一二三四五六七八九十]+[、.．])"
)

QUESTION_HEADING_RE = re.compile(
    r"[?？]|为什么|怎么|如何|什么|谁|哪|是否|到底|吗\b|吗[？?]?"
)

CODE_LOCATOR_RE = re.compile(
    r"(?i)(?://|#|<!--)?\s*(?:[\w.-]+/)+[\w.-]+\."
    r"(?:ts|tsx|js|jsx|py|md|json|yaml|yml|rs|go)"
    r"|src/"
    r"|\.(?:ts|tsx|js|jsx|py|md|json|yaml|yml)[:：]\d+"
)


class StructureHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[dict[str, str]] = []
        self._capture_tag: str | None = None
        self._buf: list[str] = []
        self._capture_link_count = 0
        self._pre_depth = 0
        self.inline_code_count = 0
        self.inline_code_texts: list[str] = []
        self.link_count = 0
        self.link_hrefs: list[str] = []
        self._inline_code_depth = 0
        self._inline_code_buf: list[str] = []
        self._seen_h1 = False
        self.strong_emphasis_count = 0
        self.strong_emphasis_texts: list[str] = []
        self._strong_depth = 0
        self._strong_buf: list[str] = []
        self.horizontal_rule_count = 0
        self.image_alt_texts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag == "hr":
            self._flush()
            if self._seen_h1 and self._pre_depth == 0:
                self.horizontal_rule_count += 1
            return
        if tag == "li" and not self._seen_h1:
            return
        if tag in {"h1", "h2", "h3", "p", "li", "pre"}:
            self._flush()
            self._capture_tag = tag
            self._buf = []
            self._capture_link_count = 0
            if tag == "pre":
                self._pre_depth += 1
        elif tag == "img":
            self._flush()
            if self._seen_h1 and self._pre_depth == 0:
                self.image_alt_texts.append(dict(attrs).get("alt") or "")
            self.blocks.append({"tag": "img", "text": ""})
        elif tag in {"strong", "b"} and self._seen_h1 and self._pre_depth == 0:
            self.strong_emphasis_count += 1
            self._strong_depth += 1
            self._strong_buf = []
        elif tag == "a" and self._seen_h1 and self._pre_depth == 0:
            self.link_count += 1
            href = dict(attrs).get("href")
            if href:
                self.link_hrefs.append(href)
            if self._capture_tag:
                self._capture_link_count += 1
        elif tag == "code" and self._pre_depth == 0:
            self.inline_code_count += 1
            self._inline_code_depth += 1
            self._inline_code_buf = []

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "code" and self._inline_code_depth:
            text = " ".join(part.strip() for part in self._inline_code_buf if part.strip())
            if text:
                self.inline_code_texts.append(text)
            self._inline_code_depth -= 1
            self._inline_code_buf = []
        if tag in {"strong", "b"} and self._strong_depth:
            text = " ".join(part.strip() for part in self._strong_buf if part.strip())
            if text:
                self.strong_emphasis_texts.append(text)
            self._strong_depth -= 1
            self._strong_buf = []
        if self._capture_tag == tag:
            self._flush()
        if tag == "pre" and self._pre_depth:
            self._pre_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._inline_code_depth:
            self._inline_code_buf.append(data)
        if self._strong_depth:
            self._strong_buf.append(data)
        if self._capture_tag:
            self._buf.append(data)

    def _flush(self) -> None:
        if not self._capture_tag:
            return
        text = " ".join(part.strip() for part in self._buf if part.strip())
        if text:
            self.blocks.append(
                {
                    "tag": self._capture_tag,
                    "text": text,
                    "links": self._capture_link_count,
                }
            )
            if self._capture_tag == "h1":
                self._seen_h1 = True
        self._capture_tag = None
        self._buf = []
        self._capture_link_count = 0

    def close(self) -> None:
        self._flush()
        super().close()


def is_url(value: str) -> bool:
    return value.startswith("http://") or value.startswith("https://")


def fetch_url(url: str) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 source-note-structure-profiler",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def median(values: list[int]) -> int:
    if not values:
        return 0
    return int(statistics.median(values))


def count_hits(text: str, words: list[str]) -> int:
    return sum(text.count(word) for word in words)


def top_explicit_transition_phrases(text: str) -> list[dict[str, Any]]:
    counts = [
        {"text": phrase, "count": text.count(phrase)}
        for phrase in EXPLICIT_TRANSITION_PHRASES
    ]
    return sorted(counts, key=lambda item: item["count"], reverse=True)[:12]


def explicit_transition_contexts(paragraphs: list[str]) -> list[dict[str, str]]:
    contexts: list[dict[str, str]] = []
    for paragraph in paragraphs:
        for phrase in EXPLICIT_TRANSITION_PHRASES:
            if phrase in paragraph:
                contexts.append(
                    {
                        "phrase": phrase,
                        "text": paragraph,
                    }
                )
                break
        if len(contexts) >= 12:
            break
    return contexts


def ratio(numerator: int, denominator: int) -> float:
    return round(numerator / denominator, 2) if denominator else 0.0


def markdown_inline_code_spans(text: str) -> list[str]:
    without_fences = re.sub(r"```[\s\S]*?```", "", text)
    return [span.strip() for span in re.findall(r"`([^`\n]+)`", without_fences)]


ASCII_IDENTIFIER_RE = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]{2,}\b")


def ascii_identifier_tokens(text: str) -> list[str]:
    text = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    text = re.sub(r"`([^`\n]+)`", r"\1", text)
    text = re.sub(r"[*#>\-]+", "", text)
    text = re.sub(r"\s+", "", text)
    return ASCII_IDENTIFIER_RE.findall(text)


def count_markdown_inline_code(text: str) -> int:
    return len(markdown_inline_code_spans(text))


def markdown_links(text: str) -> list[dict[str, str]]:
    without_fences = re.sub(r"```[\s\S]*?```", "", text)
    links: list[dict[str, str]] = []
    for match in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", without_fences):
        label = match.group(1).strip()
        href = match.group(2).strip()
        if href:
            links.append({"text": label, "href": href})
    return links


def plain_paragraph_text(text: str) -> str:
    text = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    text = re.sub(r"`([^`\n]+)`", r"\1", text)
    text = re.sub(r"[*_#>\-]+", "", text)
    return re.sub(r"\s+", "", text).strip()


def markdown_image_alts(text: str) -> list[str]:
    without_fences = re.sub(r"```[\s\S]*?```", "", text)
    return [
        match.group(1).strip()
        for match in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)", without_fences)
    ]


def markdown_opening_link_density(text: str) -> float:
    blocks: list[str] = []
    current: list[str] = []
    in_code = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not line.strip():
            if current:
                blocks.append("\n".join(current))
                current = []
            continue
        current.append(line)
    if current:
        blocks.append("\n".join(current))

    h1_index = next((i for i, block in enumerate(blocks) if block.startswith("# ")), -1)
    h2_index = next(
        (
            i
            for i, block in enumerate(blocks)
            if i > h1_index and block.startswith("## ")
        ),
        len(blocks),
    )
    opening_blocks = [
        block
        for block in blocks[h1_index + 1 : h2_index]
        if not block.startswith("![") and not block.startswith("```")
    ]
    opening_text = "\n".join(opening_blocks)
    opening_links = len(
        re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", opening_text)
    )
    return round(opening_links / max(len(opening_blocks), 1) * 100, 1)


def markdown_section_link_sections(text: str) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    in_code = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.startswith("## "):
            if current is not None:
                sections.append(current)
            current = {"heading": stripped, "links": 0}
            continue
        if current is None:
            continue
        current["links"] += len(re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", line))
    if current is not None:
        sections.append(current)
    return sections


def block_section_link_sections(blocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for block in blocks:
        if block["tag"] == "h2":
            if current is not None:
                sections.append(current)
            current = {
                "heading": block["text"],
                "links": int(block.get("links", 0)),
            }
            continue
        if current is not None:
            current["links"] += int(block.get("links", 0))
    if current is not None:
        sections.append(current)
    return sections


def image_alt_prefix_ratio(alts: list[str], image_count: int) -> float:
    prefixed = sum(
        1
        for alt in alts
        if alt.strip().startswith(("图：", "图:", "图片：", "图片:"))
    )
    return ratio(prefixed, image_count)


def top_links(
    links: list[dict[str, str]],
    limit: int = 12,
) -> list[dict[str, str]]:
    return links[:limit]


def top_inline_code_spans(spans: list[str], limit: int = 12) -> list[dict[str, Any]]:
    return [
        {"text": text, "count": count}
        for text, count in Counter(span for span in spans if span).most_common(limit)
    ]


def repeated_inline_code_spans(
    spans: list[str],
    limit: int = 12,
) -> list[dict[str, Any]]:
    repeated = [
        {"text": text, "count": count, "extra": count - 1}
        for text, count in Counter(span for span in spans if span).most_common()
        if count > 1
    ]
    return repeated[:limit]


def inline_code_repeat_extra_ratio(spans: list[str]) -> float:
    counts = Counter(span for span in spans if span)
    repeated_extra = sum(count - 1 for count in counts.values() if count > 1)
    return ratio(repeated_extra, len(spans))


def markdown_strong_emphasis_spans(text: str) -> list[str]:
    without_fences = re.sub(r"```[\s\S]*?```", "", text)
    rendered = audit.normalize_markdown_inline_text(without_fences)
    return [
        span.strip()
        for span in re.findall(r"\*\*([^*\n][\s\S]*?[^*\n])\*\*", rendered)
    ]


def top_strong_emphasis_spans(
    spans: list[str],
    limit: int = 12,
) -> list[dict[str, Any]]:
    return [
        {"text": text, "count": count}
        for text, count in Counter(span for span in spans if span).most_common(limit)
    ]


def question_mark_count(text: str) -> int:
    return sum(1 for char in text if char in {"?", "？"})


def strong_question_chain_spans(
    spans: list[str],
    limit: int = 12,
) -> list[dict[str, Any]]:
    question_spans = []
    for span in spans:
        marks = question_mark_count(span)
        if marks >= 2:
            question_spans.append(
                {
                    "text": span,
                    "question_marks": marks,
                    "chars": len(span),
                }
            )
    return sorted(
        question_spans,
        key=lambda item: (item["question_marks"], item["chars"]),
        reverse=True,
    )[:limit]


def count_markdown_strong_emphasis(text: str) -> int:
    return len(markdown_strong_emphasis_spans(text))


def explicit_image_reference_contexts(
    blocks: list[dict[str, str]],
    image_indexes: list[int],
    limit: int = 8,
) -> list[dict[str, Any]]:
    contexts: list[dict[str, Any]] = []
    text_tags = {"p", "li", "h2", "h3"}
    for index in image_indexes:
        nearby = " ".join(
            b["text"]
            for b in blocks[max(0, index - 2) : min(len(blocks), index + 3)]
            if b["tag"] in text_tags and b["text"]
        )
        hit_count = count_hits(nearby, EXPLICIT_IMAGE_REFERENCE_WORDS)
        if hit_count:
            contexts.append(
                {
                    "image_index": index,
                    "hits": hit_count,
                    "context": nearby[:180],
                }
            )
    return contexts[:limit]


def image_followup_contexts(
    blocks: list[dict[str, str]],
    image_indexes: list[int],
    limit: int = 12,
) -> tuple[int, list[dict[str, Any]]]:
    short_followups = 0
    long_contexts: list[dict[str, Any]] = []
    break_tags = {"h1", "h2", "h3", "img", "pre"}
    for index in image_indexes:
        previous_heading = next(
            (
                block["text"]
                for block in reversed(blocks[:index])
                if block["tag"] in {"h2", "h3"} and block["text"]
            ),
            "",
        )
        for block in blocks[index + 1 :]:
            if block["tag"] in break_tags:
                break
            if block["tag"] not in {"p", "li"} or not block["text"]:
                continue
            plain_text = plain_paragraph_text(block["text"])
            if 0 < len(plain_text) < 35:
                short_followups += 1
            elif len(plain_text) >= 35 and len(long_contexts) < limit:
                long_contexts.append(
                    {
                        "image_index": index,
                        "previous_heading": previous_heading,
                        "chars": len(plain_text),
                        "text": block["text"],
                    }
                )
            break
    return short_followups, long_contexts


def numbered_h3_headings(
    blocks: list[dict[str, str]],
    limit: int | None = None,
) -> list[str]:
    headings = [
        b["text"]
        for b in blocks
        if b["tag"] == "h3" and NUMBERED_H3_RE.match(b["text"])
    ]
    return headings if limit is None else headings[:limit]


def question_headings(
    blocks: list[dict[str, str]],
    limit: int | None = None,
) -> list[str]:
    headings = [
        b["text"]
        for b in blocks
        if b["tag"] in {"h2", "h3"} and QUESTION_HEADING_RE.search(b["text"])
    ]
    return headings if limit is None else headings[:limit]


def code_block_first_content_line(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("```"):
            continue
        return stripped
    return ""


def code_locator_comment_contexts(
    blocks: list[dict[str, str]],
    code_indexes: list[int],
    limit: int = 12,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    locator_contexts: list[dict[str, Any]] = []
    missing_contexts: list[dict[str, Any]] = []
    for index in code_indexes:
        first_line = code_block_first_content_line(blocks[index]["text"])
        previous_heading = next(
            (
                block["text"]
                for block in reversed(blocks[:index])
                if block["tag"] in {"h2", "h3"} and block["text"]
            ),
            "",
        )
        item = {
            "index": index,
            "first_line": first_line,
            "previous_heading": previous_heading,
        }
        if CODE_LOCATOR_RE.search(first_line):
            locator_contexts.append(item)
        else:
            missing_contexts.append(item)
    return locator_contexts[:limit], missing_contexts[:limit]


def count_markdown_horizontal_rules(text: str) -> int:
    in_code = False
    seen_h1 = False
    count = 0
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("# "):
            seen_h1 = True
            continue
        if seen_h1 and audit.is_markdown_horizontal_rule(line):
            count += 1
    return count


def profile_blocks(
    source: str,
    blocks: list[dict[str, str]],
    inline_code_count: int = 0,
    inline_code_spans: list[str] | None = None,
    link_count: int = 0,
    link_samples: list[dict[str, str]] | None = None,
    image_alt_texts: list[str] | None = None,
    opening_link_density_override: float | None = None,
    section_link_sections_override: list[dict[str, Any]] | None = None,
    strong_emphasis_count: int = 0,
    strong_emphasis_spans: list[str] | None = None,
    horizontal_rule_count: int = 0,
) -> dict[str, Any]:
    headings = [b for b in blocks if b["tag"] in {"h2", "h3"}]
    h3_blocks = [b for b in blocks if b["tag"] == "h3"]
    numbered_h3 = numbered_h3_headings(blocks)
    h1_indexes = [i for i, b in enumerate(blocks) if b["tag"] == "h1"]
    h2_indexes = [i for i, b in enumerate(blocks) if b["tag"] == "h2"]
    first_h2_index = h2_indexes[0] if h2_indexes else len(blocks)
    image_indexes = [i for i, b in enumerate(blocks) if b["tag"] == "img"]
    code_indexes = [i for i, b in enumerate(blocks) if b["tag"] == "pre"]
    paragraphs = [b["text"] for b in blocks if b["tag"] == "p" and b["text"]]
    para_lengths = [len(p) for p in paragraphs]
    paragraph_text = "\n".join(paragraphs)
    visible_text = "\n".join(b["text"] for b in blocks if b["text"])
    section_headings = [b for b in blocks if b["tag"] in {"h2", "h3"}]
    interrogative_headings = question_headings(blocks)
    colon_headings = [
        b["text"]
        for b in section_headings
        if ":" in b["text"] or "：" in b["text"]
    ]
    non_colon_headings = [
        b["text"]
        for b in section_headings
        if ":" not in b["text"] and "：" not in b["text"]
    ]
    strong_question_spans = strong_question_chain_spans(strong_emphasis_spans or [])
    code_locator_contexts, missing_code_locator_blocks = (
        code_locator_comment_contexts(blocks, code_indexes)
    )
    section_link_sections = section_link_sections_override or block_section_link_sections(
        blocks
    )
    section_link_counts = [int(item["links"]) for item in section_link_sections]
    link_dense_sections = sorted(
        [
            {
                "heading": item["heading"],
                "links": int(item["links"]),
            }
            for item in section_link_sections
            if int(item["links"]) > 0
        ],
        key=lambda item: item["links"],
        reverse=True,
    )
    long_paragraph_contexts: list[dict[str, Any]] = []
    short_paragraph_contexts: list[dict[str, Any]] = []
    short_paragraph_count = 0
    compact_paragraph_contexts: list[dict[str, Any]] = []
    near_compact_paragraph_contexts: list[dict[str, Any]] = []
    compact_paragraph_count = 0
    ascii_identifier_count = 0
    ascii_identifier_counter: Counter[str] = Counter()
    ascii_identifier_contexts: list[dict[str, Any]] = []
    reader_address_starter_count = 0
    reader_address_starter_contexts: list[dict[str, str]] = []
    body_paragraph_count = 0
    body_question_paragraph_count = 0
    body_question_contexts: list[dict[str, str]] = []
    example_paragraph_count = 0
    example_paragraph_contexts: list[dict[str, str]] = []
    causal_marker_paragraph_count = 0
    causal_marker_contexts: list[dict[str, str]] = []
    for index, block in enumerate(blocks):
        if block["tag"] != "p" or not block["text"]:
            continue
        plain_text = plain_paragraph_text(block["text"])
        previous_heading = next(
            (
                item["text"]
                for item in reversed(blocks[:index])
                if item["tag"] in {"h2", "h3"} and item["text"]
            ),
            "",
        )
        ascii_tokens = ascii_identifier_tokens(block["text"])
        ascii_identifier_count += len(ascii_tokens)
        ascii_identifier_counter.update(ascii_tokens)
        if len(ascii_tokens) >= 4 and len(ascii_identifier_contexts) < 12:
            ascii_identifier_contexts.append(
                {
                    "heading": previous_heading,
                    "count": len(ascii_tokens),
                    "tokens": ascii_tokens[:12],
                    "text": block["text"],
                }
            )
        reader_address_starter = next(
            (
                word
                for word in READER_ADDRESS_WORDS
                if plain_text.startswith(word)
            ),
            "",
        )
        if reader_address_starter:
            reader_address_starter_count += 1
            if len(reader_address_starter_contexts) < 12:
                reader_address_starter_contexts.append(
                    {
                        "heading": previous_heading,
                        "starter": reader_address_starter,
                        "text": block["text"],
                    }
                )
        if index > first_h2_index:
            body_paragraph_count += 1
            if "?" in plain_text or "？" in plain_text:
                body_question_paragraph_count += 1
                if len(body_question_contexts) < 12:
                    body_question_contexts.append(
                        {
                            "heading": previous_heading,
                            "text": block["text"],
                        }
                    )
        example_marker = next(
            (
                word
                for word in EXAMPLE_MARKER_WORDS
                if word in plain_text
            ),
            "",
        )
        if example_marker:
            example_paragraph_count += 1
            if len(example_paragraph_contexts) < 12:
                example_paragraph_contexts.append(
                    {
                        "heading": previous_heading,
                        "marker": example_marker,
                        "text": block["text"],
                    }
                )
        causal_marker = next(
            (
                word
                for word in CAUSAL_MARKER_WORDS
                if word in plain_text
            ),
            "",
        )
        if causal_marker:
            causal_marker_paragraph_count += 1
            if len(causal_marker_contexts) < 12:
                causal_marker_contexts.append(
                    {
                        "heading": previous_heading,
                        "marker": causal_marker,
                        "text": block["text"],
                    }
                )
        if 0 < len(plain_text) < 25:
            short_paragraph_count += 1
            if len(short_paragraph_contexts) < 12:
                short_paragraph_contexts.append(
                    {
                        "heading": previous_heading,
                        "chars": len(plain_text),
                        "text": block["text"],
                    }
                )
        if 0 < len(plain_text) < 35:
            compact_paragraph_count += 1
            if len(compact_paragraph_contexts) < 12:
                compact_paragraph_contexts.append(
                    {
                        "heading": previous_heading,
                        "chars": len(plain_text),
                        "text": block["text"],
                    }
                )
        elif 35 <= len(plain_text) <= 50 and len(near_compact_paragraph_contexts) < 12:
            near_compact_paragraph_contexts.append(
                {
                    "heading": previous_heading,
                    "chars": len(plain_text),
                    "text": block["text"],
                }
            )
        if len(plain_text) <= 180:
            continue
        long_paragraph_contexts.append(
            {
                "heading": previous_heading,
                "chars": len(plain_text),
                "text": block["text"],
            }
        )

    heading_quality = sum(
        1
        for b in headings
        if audit.contains_any(b["text"], audit.QUESTION_OR_MECHANISM_WORDS)
    )

    explained_images = 0
    for index in image_indexes:
        nearby = " ".join(
            b["text"] for b in blocks[index + 1 : index + 4] if b["text"]
        )
        if len(nearby) >= 35 and audit.contains_any(
            nearby, audit.IMAGE_EXPLANATION_WORDS
        ):
            explained_images += 1

    explicit_image_contexts = explicit_image_reference_contexts(
        blocks,
        image_indexes,
    )
    short_image_followups, long_image_followup_contexts = image_followup_contexts(
        blocks,
        image_indexes,
    )

    adjacent_image_pairs = 0
    adjacent_image_run_contexts: list[dict[str, Any]] = []
    index = 0
    while index < len(blocks):
        if blocks[index]["tag"] != "img":
            index += 1
            continue
        run_start = index
        while index < len(blocks) and blocks[index]["tag"] == "img":
            index += 1
        run_length = index - run_start
        if run_length < 2:
            continue
        adjacent_image_pairs += run_length - 1
        previous_heading = next(
            (
                block["text"]
                for block in reversed(blocks[:run_start])
                if block["tag"] in {"h2", "h3"} and block["text"]
            ),
            "",
        )
        adjacent_image_run_contexts.append(
            {
                "heading": previous_heading,
                "length": run_length,
                "images": [
                    block["text"]
                    for block in blocks[run_start:index]
                ],
            }
        )

    explained_code_blocks = 0
    immediate_code_explanations = 0
    unexplained_code_contexts: list[dict[str, Any]] = []
    for index in code_indexes:
        after_blocks: list[dict[str, str]] = []
        for block in blocks[index + 1 :]:
            if block["tag"] in {"h2", "h3", "pre", "img"}:
                break
            if block["tag"] in {"p", "li"} and block["text"]:
                after_blocks.append(block)
            if len(after_blocks) >= 4:
                break
        next_block = blocks[index + 1] if index + 1 < len(blocks) else None
        if next_block and next_block["tag"] in {"p", "li"} and next_block["text"]:
            immediate_code_explanations += 1
        if after_blocks:
            explained_code_blocks += 1
        else:
            previous_heading = next(
                (
                    block["text"]
                    for block in reversed(blocks[:index])
                    if block["tag"] in {"h2", "h3"} and block["text"]
                ),
                "",
            )
            unexplained_code_contexts.append(
                {
                    "index": index,
                    "previous_heading": previous_heading,
                }
            )

    closed_sections = 0
    comparison_sections = 0
    image_sections = 0
    image_rich_sections = 0
    h2_direct_h3_sections: list[str] = []
    thin_h2_lead_contexts: list[dict[str, Any]] = []
    h2_image_tail_contexts: list[dict[str, str]] = []
    image_section_counts: list[dict[str, Any]] = []
    image_section_load: list[dict[str, Any]] = []
    h3_section_counts: list[dict[str, Any]] = []
    code_section_counts: list[dict[str, Any]] = []
    reader_guidance_section_hits: list[dict[str, Any]] = []
    reader_address_section_hits: list[dict[str, Any]] = []
    body_question_section_hits: list[dict[str, Any]] = []
    example_section_hits: list[dict[str, Any]] = []
    for position, start_index in enumerate(h2_indexes):
        end_index = (
            h2_indexes[position + 1]
            if position + 1 < len(h2_indexes)
            else len(blocks)
        )
        first_section_text_block = next(
            (
                b
                for b in blocks[start_index + 1 : end_index]
                if b["tag"] not in {"img", "pre"} and b["text"]
            ),
            None,
        )
        if first_section_text_block and first_section_text_block["tag"] == "h3":
            h2_direct_h3_sections.append(blocks[start_index]["text"])
        first_prose_block = next(
            (
                b
                for b in blocks[start_index + 1 : end_index]
                if b["tag"] in {"p", "li"} and b["text"]
            ),
            None,
        )
        first_prose_text = first_prose_block["text"].strip() if first_prose_block else ""
        if not first_prose_text or len(first_prose_text) < 10:
            thin_h2_lead_contexts.append(
                {
                    "heading": blocks[start_index]["text"],
                    "chars": len(first_prose_text),
                    "text": first_prose_text,
                }
            )
        image_count = sum(
            1 for b in blocks[start_index + 1 : end_index] if b["tag"] == "img"
        )
        last_section_block = next(
            (
                b
                for b in reversed(blocks[start_index + 1 : end_index])
                if b["tag"] != "h2" and b["text"].strip()
            ),
            None,
        )
        if last_section_block and last_section_block["tag"] == "img":
            h2_image_tail_contexts.append(
                {
                    "heading": blocks[start_index]["text"],
                    "image": last_section_block["text"],
                }
            )
        if image_count:
            image_sections += 1
        if image_count >= 2:
            image_rich_sections += 1
        image_section_counts.append(
            {
                "heading": blocks[start_index]["text"],
                "images": image_count,
            }
        )
        section_blocks = [
            b["text"]
            for b in blocks[start_index + 1 : end_index]
            if b["tag"] not in {"h1", "h2", "h3", "img", "pre"} and b["text"]
        ]
        section_h3_count = sum(
            1 for b in blocks[start_index + 1 : end_index] if b["tag"] == "h3"
        )
        section_code_count = sum(
            1 for b in blocks[start_index + 1 : end_index] if b["tag"] == "pre"
        )
        section_paragraph_blocks = [
            b
            for b in blocks[start_index + 1 : end_index]
            if b["tag"] == "p" and b["text"]
        ]
        section_question_paragraph_count = sum(
            1
            for b in section_paragraph_blocks
            if "?" in plain_paragraph_text(b["text"])
            or "？" in plain_paragraph_text(b["text"])
        )
        section_example_paragraph_count = sum(
            1
            for b in section_paragraph_blocks
            if audit.contains_any(
                plain_paragraph_text(b["text"]),
                EXAMPLE_MARKER_WORDS,
            )
        )
        h3_section_counts.append(
            {
                "heading": blocks[start_index]["text"],
                "h3": section_h3_count,
            }
        )
        code_section_counts.append(
            {
                "heading": blocks[start_index]["text"],
                "code_blocks": section_code_count,
            }
        )
        body_question_section_hits.append(
            {
                "heading": blocks[start_index]["text"],
                "question_paragraphs": section_question_paragraph_count,
                "paragraphs": len(section_paragraph_blocks),
                "ratio": ratio(
                    section_question_paragraph_count,
                    len(section_paragraph_blocks),
                ),
            }
        )
        example_section_hits.append(
            {
                "heading": blocks[start_index]["text"],
                "example_paragraphs": section_example_paragraph_count,
                "paragraphs": len(section_paragraph_blocks),
                "ratio": ratio(
                    section_example_paragraph_count,
                    len(section_paragraph_blocks),
                ),
            }
        )
        image_section_load.append(
            {
                "heading": blocks[start_index]["text"],
                "paragraphs": len(section_blocks),
                "images": image_count,
                "h3": section_h3_count,
                "paragraphs_per_image": round(
                    len(section_blocks) / max(image_count, 1),
                    1,
                ),
            }
        )
        tail = " ".join(section_blocks[-4:])
        if audit.contains_any(tail, audit.SECTION_CLOSURE_WORDS):
            closed_sections += 1
        section_text = " ".join(section_blocks)
        reader_guidance_section_hits.append(
            {
                "heading": blocks[start_index]["text"],
                "guidance_hits": count_hits(section_text, READER_GUIDANCE_WORDS),
                "paragraphs": len(section_blocks),
            }
        )
        reader_address_section_hits.append(
            {
                "heading": blocks[start_index]["text"],
                "reader_address_hits": count_hits(section_text, READER_ADDRESS_WORDS),
                "paragraphs": len(section_blocks),
            }
        )
        if count_hits(section_text, audit.COMPARISON_WORDS) >= 4:
            comparison_sections += 1

    image_count_frequencies = Counter(
        item["images"] for item in image_section_counts
    )
    dominant_image_count = (
        image_count_frequencies.most_common(1)[0][0]
        if image_count_frequencies
        else 0
    )
    dominant_image_count_sections = [
        item["heading"]
        for item in image_section_counts
        if item["images"] == dominant_image_count
    ]
    max_h3_per_h2 = max((item["h3"] for item in h3_section_counts), default=0)
    h3_dense_sections = [
        item for item in h3_section_counts if item["h3"] == max_h3_per_h2
    ]
    zero_h3_sections = [
        item["heading"] for item in h3_section_counts if item["h3"] == 0
    ]
    max_code_blocks_per_h2 = max(
        (item["code_blocks"] for item in code_section_counts),
        default=0,
    )
    code_dense_sections = [
        item
        for item in code_section_counts
        if item["code_blocks"] == max_code_blocks_per_h2
    ]

    first_h2 = h2_indexes[0] if h2_indexes else len(blocks)
    first_h1 = h1_indexes[0] if h1_indexes else -1
    opening_blocks = (
        blocks[first_h1 + 1 : first_h2]
        if 0 <= first_h1 < first_h2
        else blocks[:first_h2]
    )
    opening_text_blocks = [
        b
        for b in opening_blocks
        if b["tag"] not in {"h1", "img", "pre"} and b["text"]
    ]
    opening_paragraph_blocks = [
        b for b in opening_blocks if b["tag"] == "p" and b["text"]
    ]
    first_opening_image_index = next(
        (index for index, block in enumerate(opening_blocks) if block["tag"] == "img"),
        None,
    )
    opening_text_blocks_before_first_image = (
        sum(
            1
            for block in opening_blocks[:first_opening_image_index]
            if block["tag"] not in {"h1", "img", "pre"} and block["text"]
        )
        if first_opening_image_index is not None
        else len(opening_text_blocks)
    )
    opening_link_count = sum(int(b.get("links", 0)) for b in opening_text_blocks)
    opening = " ".join(
        b["text"]
        for b in opening_text_blocks
    )

    return {
        "source": source,
        "h1": sum(1 for b in blocks if b["tag"] == "h1"),
        "h2": len(h2_indexes),
        "h3": sum(1 for b in blocks if b["tag"] == "h3"),
        "h3_per_h2": round(
            sum(1 for b in blocks if b["tag"] == "h3") / max(len(h2_indexes), 1),
            2,
        ),
        "h3_section_ratio": ratio(
            sum(1 for item in h3_section_counts if item["h3"] > 0),
            len(h2_indexes),
        ),
        "h3_section_counts": h3_section_counts,
        "zero_h3_sections": zero_h3_sections[:12],
        "max_h3_per_h2": max_h3_per_h2,
        "h3_dense_sections": h3_dense_sections[:12],
        "h2_direct_h3_ratio": ratio(len(h2_direct_h3_sections), len(h2_indexes)),
        "h2_direct_h3_sections": h2_direct_h3_sections[:12],
        "numbered_h3_ratio": ratio(len(numbered_h3), len(h3_blocks)),
        "numbered_h3_headings": numbered_h3[:12],
        "question_heading_ratio": ratio(
            len(interrogative_headings),
            len(section_headings),
        ),
        "question_headings": interrogative_headings[:12],
        "heading_colon_ratio": ratio(
            len(colon_headings),
            len(section_headings),
        ),
        "colon_headings": colon_headings[:12],
        "non_colon_headings": non_colon_headings[:12],
        "body_question_paragraph_ratio": ratio(
            body_question_paragraph_count,
            body_paragraph_count,
        ),
        "body_question_contexts": body_question_contexts,
        "body_question_section_hits": body_question_section_hits,
        "example_paragraph_ratio": ratio(example_paragraph_count, len(paragraphs)),
        "example_paragraph_contexts": example_paragraph_contexts,
        "example_section_hits": example_section_hits,
        "thin_h2_lead_ratio": ratio(len(thin_h2_lead_contexts), len(h2_indexes)),
        "thin_h2_lead_contexts": thin_h2_lead_contexts[:12],
        "h2_image_tail_ratio": ratio(len(h2_image_tail_contexts), len(h2_indexes)),
        "h2_image_tail_contexts": h2_image_tail_contexts[:12],
        "adjacent_image_pair_ratio": ratio(adjacent_image_pairs, len(image_indexes)),
        "adjacent_image_run_contexts": adjacent_image_run_contexts[:12],
        "short_image_followup_ratio": ratio(
            short_image_followups,
            len(image_indexes),
        ),
        "long_image_followup_contexts": long_image_followup_contexts[:12],
        "paragraphs": len(paragraphs),
        "long_paragraph_gt180_ratio": ratio(
            len(long_paragraph_contexts),
            len(paragraphs),
        ),
        "long_paragraph_contexts": long_paragraph_contexts[:12],
        "short_paragraph_lt25_ratio": ratio(
            short_paragraph_count,
            len(paragraphs),
        ),
        "short_paragraph_contexts": short_paragraph_contexts[:12],
        "compact_paragraph_lt35_ratio": ratio(
            compact_paragraph_count,
            len(paragraphs),
        ),
        "compact_paragraph_contexts": compact_paragraph_contexts[:12],
        "near_compact_paragraph_contexts": near_compact_paragraph_contexts[:12],
        "images": len(image_indexes),
        "paragraphs_per_image": round(
            len(paragraphs) / max(len(image_indexes), 1),
            2,
        ),
        "code_blocks": len(code_indexes),
        "code_explanation_ratio": ratio(explained_code_blocks, len(code_indexes)),
        "max_code_blocks_per_h2": max_code_blocks_per_h2,
        "code_locator_comment_ratio": ratio(
            len(code_locator_contexts),
            len(code_indexes),
        ),
        "code_locator_comment_count": len(code_locator_contexts),
        "code_locator_comments": code_locator_contexts,
        "missing_code_locator_blocks": missing_code_locator_blocks,
        "code_section_counts": code_section_counts,
        "code_dense_sections": code_dense_sections[:12],
        "immediate_code_explanation_ratio": ratio(
            immediate_code_explanations,
            len(code_indexes),
        ),
        "unexplained_code_blocks": len(unexplained_code_contexts),
        "unexplained_code_contexts": unexplained_code_contexts[:8],
        "list_items": sum(1 for b in blocks if b["tag"] == "li"),
        "link_count": link_count,
        "link_density": round(
            link_count / max(len(paragraphs), 1) * 100,
            1,
        ),
        "link_samples": top_links(link_samples or []),
        "max_links_per_h2": max(section_link_counts, default=0),
        "section_link_counts": section_link_counts,
        "link_dense_sections": link_dense_sections[:12],
        "strong_emphasis_count": strong_emphasis_count,
        "strong_emphasis_density": round(
            strong_emphasis_count / max(len(paragraphs), 1) * 100,
            1,
        ),
        "top_strong_emphasis_spans": top_strong_emphasis_spans(
            strong_emphasis_spans or []
        ),
        "strong_question_chain_count": len(strong_question_spans),
        "strong_question_chain_spans": strong_question_spans,
        "horizontal_rule_count": horizontal_rule_count,
        "opening_image_count": sum(1 for b in opening_blocks if b["tag"] == "img"),
        "opening_text_blocks_before_first_image": opening_text_blocks_before_first_image,
        "opening_paragraphs_before_h2": len(opening_paragraph_blocks),
        "opening_paragraph_contexts": [
            {
                "chars": len(plain_paragraph_text(block["text"])),
                "text": block["text"],
            }
            for block in opening_paragraph_blocks[:20]
        ],
        "opening_link_density": opening_link_density_override
        if opening_link_density_override is not None
        else round(opening_link_count / max(len(opening_text_blocks), 1) * 100, 1),
        "inline_code_spans": inline_code_count,
        "top_inline_code_spans": top_inline_code_spans(inline_code_spans or []),
        "inline_code_repeat_extra_ratio": inline_code_repeat_extra_ratio(
            inline_code_spans or []
        ),
        "repeated_inline_code_spans": repeated_inline_code_spans(
            inline_code_spans or []
        ),
        "inline_code_density": round(
            inline_code_count / max(len(paragraphs), 1) * 100,
            1,
        ),
        "ascii_identifier_density": round(
            ascii_identifier_count / max(len(paragraphs), 1) * 100,
            1,
        ),
        "top_ascii_identifiers": [
            {"text": text, "count": count}
            for text, count in ascii_identifier_counter.most_common(12)
        ],
        "ascii_identifier_contexts": ascii_identifier_contexts,
        "image_section_counts": image_section_counts,
        "dominant_image_count": dominant_image_count,
        "dominant_image_count_sections": dominant_image_count_sections[:12],
        "dominant_image_count_section_ratio": ratio(
            len(dominant_image_count_sections),
            len(h2_indexes),
        ),
        "two_image_section_ratio": ratio(
            sum(1 for item in image_section_counts if item["images"] == 2),
            len(h2_indexes),
        ),
        "image_section_load": sorted(
            image_section_load,
            key=lambda item: (
                item["paragraphs_per_image"],
                item["paragraphs"],
                item["h3"],
            ),
            reverse=True,
        ),
        "reader_guidance_section_hits": reader_guidance_section_hits,
        "reader_address_section_hits": reader_address_section_hits,
        "artifact_meta_signal_count": count_hits(visible_text, ARTIFACT_META_WORDS),
        "avg_paragraph_chars": round(sum(para_lengths) / len(para_lengths), 1)
        if para_lengths
        else 0,
        "median_paragraph_chars": median(para_lengths),
        "heading_quality_ratio": ratio(heading_quality, len(headings)),
        "explained_image_ratio": ratio(explained_images, len(image_indexes)),
        "explicit_image_reference_ratio": ratio(
            len(explicit_image_contexts),
            len(image_indexes),
        ),
        "image_alt_prefix_ratio": image_alt_prefix_ratio(
            image_alt_texts or [],
            len(image_indexes),
        ),
        "explicit_image_reference_contexts": explicit_image_contexts,
        "image_section_coverage": ratio(image_sections, len(h2_indexes)),
        "image_rich_section_ratio": ratio(image_rich_sections, len(h2_indexes)),
        "closed_section_ratio": ratio(closed_sections, len(h2_indexes)),
        "opening_questions": opening.count("?") + opening.count("？"),
        "opening_tension_hits": count_hits(opening, audit.OPENING_TENSION_WORDS),
        "comparison_section_ratio": ratio(comparison_sections, len(h2_indexes)),
        "reader_guidance_density": round(
            count_hits(paragraph_text, READER_GUIDANCE_WORDS)
            / max(len(paragraphs), 1)
            * 100,
            1,
        ),
        "reader_address_density": round(
            count_hits(paragraph_text, READER_ADDRESS_WORDS)
            / max(len(paragraphs), 1)
            * 100,
            1,
        ),
        "reader_address_starter_ratio": ratio(
            reader_address_starter_count,
            len(paragraphs),
        ),
        "reader_address_starter_contexts": reader_address_starter_contexts,
        "explicit_transition_density": round(
            count_hits(paragraph_text, EXPLICIT_TRANSITION_PHRASES)
            / max(len(paragraphs), 1)
            * 100,
            1,
        ),
        "top_explicit_transition_phrases": top_explicit_transition_phrases(
            paragraph_text
        ),
        "explicit_transition_contexts": explicit_transition_contexts(paragraphs),
        "causal_marker_paragraph_ratio": ratio(
            causal_marker_paragraph_count,
            len(paragraphs),
        ),
        "causal_marker_contexts": causal_marker_contexts,
    }


def profile_markdown(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    inline_spans = markdown_inline_code_spans(text)
    links = markdown_links(text)
    image_alts = markdown_image_alts(text)
    strong_spans = markdown_strong_emphasis_spans(text)
    blocks = []
    for block in audit.extract_blocks(text.splitlines()):
        tag = "p"
        if block.startswith("# "):
            tag = "h1"
        elif block.startswith("## "):
            tag = "h2"
        elif block.startswith("### "):
            tag = "h3"
        elif block.startswith("!["):
            tag = "img"
        elif block.startswith("```"):
            tag = "pre"
        elif re.match(r"\s*(?:[-*+] |\d+\. )", block):
            for item in re.findall(r"(?m)^\s*(?:[-*+] |\d+\. ).+", block):
                blocks.append(
                    {
                        "tag": "li",
                        "text": item.strip(),
                        "links": len(
                            re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", item)
                        ),
                    }
                )
            continue
        blocks.append(
            {
                "tag": tag,
                "text": block,
                "links": len(re.findall(r"(?<!!)\[[^\]]+\]\([^)]+\)", block)),
            }
        )
    return profile_blocks(
        str(path),
        blocks,
        inline_code_count=len(inline_spans),
        inline_code_spans=inline_spans,
        link_count=len(links),
        link_samples=links,
        image_alt_texts=image_alts,
        opening_link_density_override=markdown_opening_link_density(text),
        section_link_sections_override=markdown_section_link_sections(text),
        strong_emphasis_count=len(strong_spans),
        strong_emphasis_spans=strong_spans,
        horizontal_rule_count=count_markdown_horizontal_rules(text),
    )


def profile_html_url(url: str) -> dict[str, Any]:
    parser = StructureHTMLParser()
    parser.feed(fetch_url(url))
    parser.close()
    return profile_blocks(
        url,
        parser.blocks,
        inline_code_count=parser.inline_code_count,
        inline_code_spans=parser.inline_code_texts,
        link_count=parser.link_count,
        link_samples=[
            {"text": href, "href": href}
            for href in parser.link_hrefs[:12]
        ],
        image_alt_texts=parser.image_alt_texts,
        strong_emphasis_count=parser.strong_emphasis_count,
        strong_emphasis_spans=parser.strong_emphasis_texts,
        horizontal_rule_count=parser.horizontal_rule_count,
    )


def profile_source(source: str) -> dict[str, Any]:
    if is_url(source):
        return profile_html_url(source)
    return profile_markdown(Path(source))


def summarize_reference(profiles: list[dict[str, Any]]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    for key in PROFILE_KEYS:
        values = [float(profile[key]) for profile in profiles]
        summary[key] = {
            "min": min(values),
            "median": statistics.median(values),
            "max": max(values),
        }
    return summary


def summarize_budget_adjustments(adjustments: dict[str, Any]) -> list[str]:
    summaries: list[str] = []
    labels = {
        "paragraphs": "Paragraph budget",
        "images": "Visual budget",
        "code_blocks": "Code-block budget",
    }
    for key in ("images", "code_blocks", "paragraphs"):
        if key not in adjustments:
            continue
        item = adjustments[key]
        summaries.append(
            f"{labels.get(key, key)}: candidate has {item['candidate']:g}; "
            f"references range {item['reference_observed_min']:g}-"
            f"{item['reference_observed_max']:g} "
            f"(median {item['reference_median']:g}); "
            f"project floor {item['project_floor']:g} applied. "
            "Use this as a volume adjustment only; still verify rhythm, "
            "mechanism quality, explanation proximity, and comparison density."
        )
    return summaries


def drift_tolerance(key: str, median: float) -> float:
    if key in {
        "h3_per_h2",
        "explicit_image_reference_ratio",
        "numbered_h3_ratio",
        "image_alt_prefix_ratio",
        "h2_direct_h3_ratio",
        "thin_h2_lead_ratio",
        "h2_image_tail_ratio",
        "adjacent_image_pair_ratio",
        "long_paragraph_gt180_ratio",
        "short_paragraph_lt25_ratio",
        "compact_paragraph_lt35_ratio",
        "dominant_image_count_section_ratio",
        "two_image_section_ratio",
        "question_heading_ratio",
        "image_rich_section_ratio",
        "code_explanation_ratio",
        "strong_question_chain_count",
        "code_locator_comment_ratio",
        "inline_code_repeat_extra_ratio",
        "reader_address_starter_ratio",
        "heading_colon_ratio",
        "body_question_paragraph_ratio",
        "example_paragraph_ratio",
        "causal_marker_paragraph_ratio",
    }:
        return max(0.1, abs(median) * 0.1)
    return max(1.0, abs(median) * 0.1)


def median_drift_warnings(
    candidate: dict[str, Any],
    reference_summary: dict[str, Any],
    budget_adjustments: dict[str, Any],
) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []

    for key, reason in BELOW_MEDIAN_WARNING_KEYS.items():
        if key in budget_adjustments:
            continue
        candidate_value = float(candidate[key])
        bounds = reference_summary[key]
        median_value = float(bounds["median"])
        if candidate_value < median_value - drift_tolerance(key, median_value):
            warning = {
                "key": key,
                "direction": "below_reference_median",
                "candidate": candidate_value,
                "reference_min": bounds["min"],
                "reference_median": bounds["median"],
                "reference_max": bounds["max"],
                "reason": reason,
            }
            if key == "reader_guidance_density":
                warning["low_guidance_sections"] = sorted(
                    candidate.get("reader_guidance_section_hits", []),
                    key=lambda item: (item.get("guidance_hits", 0), -item.get("paragraphs", 0)),
                )[:5]
            if key == "reader_address_density":
                warning["low_reader_address_sections"] = sorted(
                    candidate.get("reader_address_section_hits", []),
                    key=lambda item: (
                        item.get("reader_address_hits", 0),
                        -item.get("paragraphs", 0),
                    ),
                )[:5]
            if key == "h3_per_h2":
                warning["low_subsection_sections"] = sorted(
                    candidate.get("image_section_load", []),
                    key=lambda item: (
                        item.get("h3", 0),
                        -item.get("paragraphs", 0),
                    ),
                )[:5]
            if key == "code_explanation_ratio":
                warning["unexplained_code_blocks"] = candidate.get(
                    "unexplained_code_blocks",
                    0,
                )
                warning["unexplained_code_contexts"] = candidate.get(
                    "unexplained_code_contexts",
                    [],
                )
            if key == "max_code_blocks_per_h2":
                warning["code_dense_sections"] = candidate.get(
                    "code_dense_sections",
                    [],
                )
                warning["code_section_counts"] = candidate.get(
                    "code_section_counts",
                    [],
                )
            if key == "code_locator_comment_ratio":
                warning["missing_code_locator_blocks"] = candidate.get(
                    "missing_code_locator_blocks",
                    [],
                )
            if key == "strong_emphasis_density":
                warning["top_strong_emphasis_spans"] = candidate.get(
                    "top_strong_emphasis_spans",
                    [],
                )
            if key == "short_paragraph_lt25_ratio":
                warning["short_paragraph_contexts"] = candidate.get(
                    "short_paragraph_contexts",
                    [],
                )
            if key == "compact_paragraph_lt35_ratio":
                warning["compact_paragraph_contexts"] = candidate.get(
                    "compact_paragraph_contexts",
                    [],
                )
                warning["near_compact_paragraph_contexts"] = candidate.get(
                    "near_compact_paragraph_contexts",
                    [],
                )
            if key == "short_image_followup_ratio":
                warning["long_image_followup_contexts"] = candidate.get(
                    "long_image_followup_contexts",
                    [],
                )
            if key == "heading_colon_ratio":
                warning["non_colon_headings"] = candidate.get(
                    "non_colon_headings",
                    [],
                )
            if key == "body_question_paragraph_ratio":
                warning["body_question_contexts"] = candidate.get(
                    "body_question_contexts",
                    [],
                )
                warning["body_question_section_hits"] = sorted(
                    candidate.get("body_question_section_hits", []),
                    key=lambda item: (
                        item.get("ratio", 0),
                        item.get("question_paragraphs", 0),
                        -item.get("paragraphs", 0),
                    ),
                )[:8]
            if key == "example_paragraph_ratio":
                warning["example_paragraph_contexts"] = candidate.get(
                    "example_paragraph_contexts",
                    [],
                )
                warning["example_section_hits"] = sorted(
                    candidate.get("example_section_hits", []),
                    key=lambda item: (
                        item.get("ratio", 0),
                        item.get("example_paragraphs", 0),
                        -item.get("paragraphs", 0),
                    ),
                )[:8]
            warnings.append(warning)

    for key, reason in ABOVE_MEDIAN_WARNING_KEYS.items():
        if key in budget_adjustments:
            continue
        candidate_value = float(candidate[key])
        bounds = reference_summary[key]
        median_value = float(bounds["median"])
        if candidate_value > median_value + drift_tolerance(key, median_value):
            warning = {
                "key": key,
                "direction": "above_reference_median",
                "candidate": candidate_value,
                "reference_min": bounds["min"],
                "reference_median": bounds["median"],
                "reference_max": bounds["max"],
                "reason": reason,
            }
            if key == "inline_code_density":
                warning["top_inline_code_spans"] = candidate.get(
                    "top_inline_code_spans",
                    [],
                )
            if key == "inline_code_repeat_extra_ratio":
                warning["repeated_inline_code_spans"] = candidate.get(
                    "repeated_inline_code_spans",
                    [],
                )
            if key == "ascii_identifier_density":
                warning["top_ascii_identifiers"] = candidate.get(
                    "top_ascii_identifiers",
                    [],
                )
                warning["ascii_identifier_contexts"] = candidate.get(
                    "ascii_identifier_contexts",
                    [],
                )
            if key == "strong_emphasis_count":
                warning["top_strong_emphasis_spans"] = candidate.get(
                    "top_strong_emphasis_spans",
                    [],
                )
            if key == "strong_question_chain_count":
                warning["strong_question_chain_spans"] = candidate.get(
                    "strong_question_chain_spans",
                    [],
                )
            if key == "explicit_transition_density":
                warning["top_explicit_transition_phrases"] = candidate.get(
                    "top_explicit_transition_phrases",
                    [],
                )
                warning["explicit_transition_contexts"] = candidate.get(
                    "explicit_transition_contexts",
                    [],
                )
            if key == "causal_marker_paragraph_ratio":
                warning["causal_marker_contexts"] = candidate.get(
                    "causal_marker_contexts",
                    [],
                )
            if key == "reader_address_starter_ratio":
                warning["reader_address_starter_contexts"] = candidate.get(
                    "reader_address_starter_contexts",
                    [],
                )
            if key == "explicit_image_reference_ratio":
                warning["explicit_image_reference_contexts"] = candidate.get(
                    "explicit_image_reference_contexts",
                    [],
                )
            if key == "paragraphs_per_image":
                warning["image_section_load"] = candidate.get(
                    "image_section_load",
                    [],
                )[:5]
            if key == "numbered_h3_ratio":
                warning["numbered_h3_headings"] = candidate.get(
                    "numbered_h3_headings",
                    [],
                )
            if key == "question_heading_ratio":
                warning["question_headings"] = candidate.get(
                    "question_headings",
                    [],
                )
            if key == "h2_direct_h3_ratio":
                warning["h2_direct_h3_sections"] = candidate.get(
                    "h2_direct_h3_sections",
                    [],
                )
            if key == "thin_h2_lead_ratio":
                warning["thin_h2_lead_contexts"] = candidate.get(
                    "thin_h2_lead_contexts",
                    [],
                )
            if key == "h2_image_tail_ratio":
                warning["h2_image_tail_contexts"] = candidate.get(
                    "h2_image_tail_contexts",
                    [],
                )
            if key == "adjacent_image_pair_ratio":
                warning["adjacent_image_run_contexts"] = candidate.get(
                    "adjacent_image_run_contexts",
                    [],
                )
            if key == "long_paragraph_gt180_ratio":
                warning["long_paragraph_contexts"] = candidate.get(
                    "long_paragraph_contexts",
                    [],
                )
            if key == "opening_paragraphs_before_h2":
                warning["opening_paragraph_contexts"] = candidate.get(
                    "opening_paragraph_contexts",
                    [],
                )
            if key in {
                "dominant_image_count_section_ratio",
                "two_image_section_ratio",
                "image_rich_section_ratio",
            }:
                warning["image_section_counts"] = candidate.get(
                    "image_section_counts",
                    [],
                )
                warning["dominant_image_count"] = candidate.get(
                    "dominant_image_count",
                    0,
                )
                warning["dominant_image_count_sections"] = candidate.get(
                    "dominant_image_count_sections",
                    [],
                )
            if key == "h3_section_ratio":
                warning["h3_section_counts"] = candidate.get(
                    "h3_section_counts",
                    [],
                )
                warning["zero_h3_sections"] = candidate.get(
                    "zero_h3_sections",
                    [],
                )
            if key == "code_locator_comment_ratio":
                warning["code_locator_comments"] = candidate.get(
                    "code_locator_comments",
                    [],
                )
            warnings.append(warning)

    return warnings


def compare(candidate: dict[str, Any], references: list[dict[str, Any]]) -> dict[str, Any]:
    reference_summary = summarize_reference(references)
    metrics: dict[str, Any] = {}
    budget_adjustments: dict[str, Any] = {}
    misses: list[str] = []

    for key in PROFILE_KEYS:
        candidate_value = float(candidate[key])
        bounds = reference_summary[key]
        observed_low = bounds["min"]
        low = bounds["min"]
        high = bounds["max"]
        tolerance = 0.0
        if key not in HIGHER_IS_BETTER_KEYS:
            if key in STRICT_RANGE_KEYS:
                tolerance = 0.0
            else:
                tolerance = max(1.0, abs(float(bounds["median"])) * 0.03)
        # Allow smaller project-specific notes to use fewer diagrams/code blocks, but
        # keep ratios and rhythm close to the reference range.
        if key in {"images", "code_blocks", "paragraphs"}:
            floor = float(audit.DEFAULT_THRESHOLDS.get(f"{key}_min", low))
            low = min(low, floor)
            if low < observed_low:
                budget_adjustments[key] = {
                    "candidate": candidate_value,
                    "reference_observed_min": observed_low,
                    "reference_median": bounds["median"],
                    "reference_observed_max": bounds["max"],
                    "applied_min": low,
                    "project_floor": floor,
                    "reason": (
                        "project-size floor applied; compare structural rhythm and "
                        "explanation quality separately from raw artifact volume"
                    ),
                }
        if key in HIGHER_IS_BETTER_KEYS:
            in_range = candidate_value >= low
        else:
            in_range = (low - tolerance) <= candidate_value <= (high + tolerance)
        metrics[key] = {
            "candidate": candidate_value,
            "reference_min": low,
            "reference_median": bounds["median"],
            "reference_max": high,
            "in_range": in_range,
        }
        if not in_range:
            misses.append(key)

    return {
        "candidate": candidate,
        "reference_summary": reference_summary,
        "budget_adjustments": budget_adjustments,
        "budget_adjustment_summary": summarize_budget_adjustments(
            budget_adjustments
        ),
        "median_drift_warnings": median_drift_warnings(
            candidate,
            reference_summary,
            budget_adjustments,
        ),
        "metrics": metrics,
        "misses": misses,
        "passed": not misses,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    profile_parser = subparsers.add_parser("profile")
    profile_parser.add_argument("source")

    compare_parser = subparsers.add_parser("compare")
    compare_parser.add_argument("--candidate", required=True)
    compare_parser.add_argument("--reference", action="append", required=True)

    args = parser.parse_args()

    if args.command == "profile":
        print(json.dumps(profile_source(args.source), ensure_ascii=False, indent=2))
        return 0

    candidate = profile_source(args.candidate)
    references = [profile_source(source) for source in args.reference]
    result = compare(candidate, references)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
