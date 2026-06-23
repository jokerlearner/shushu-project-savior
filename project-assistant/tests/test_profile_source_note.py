from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "profile_source_note.py"
SPEC = importlib.util.spec_from_file_location("profile_source_note", SCRIPT_PATH)
profile = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(profile)


class ProfileSourceNoteTests(unittest.TestCase):
    def test_question_heading_ratio_counts_interrogative_h2_h3_only(self) -> None:
        blocks = [
            {"tag": "h1", "text": "为什么总标题不参与局部节奏？"},
            {"tag": "h2", "text": "为什么要拆 Agent？"},
            {"tag": "h3", "text": "状态边界"},
            {"tag": "h2", "text": "协作机制"},
            {"tag": "h3", "text": "谁负责返工？"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["question_heading_ratio"], 0.5)
        self.assertEqual(
            result["question_headings"],
            ["为什么要拆 Agent？", "谁负责返工？"],
        )

    def test_heading_colon_ratio_counts_two_part_h2_h3_headings(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "一、先看入口：请求怎么变成长任务"},
            {"tag": "h3", "text": "状态边界"},
            {"tag": "h2", "text": "二、失败边界: 谁负责接住"},
            {"tag": "h3", "text": "报告草稿保底路径"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["heading_colon_ratio"], 0.5)
        self.assertEqual(
            result["non_colon_headings"],
            ["状态边界", "报告草稿保底路径"],
        )

    def test_compare_flags_low_heading_colon_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "请求入口"},
                {"tag": "h3", "text": "状态边界"},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "请求入口：普通问答怎么变成长任务"},
                {"tag": "h3", "text": "状态边界：字段怎么接力"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("heading_colon_ratio", result["misses"])
        warnings = [
            warning
            for warning in result["median_drift_warnings"]
            if warning["key"] == "heading_colon_ratio"
        ]
        self.assertTrue(warnings)
        self.assertEqual(warnings[0]["non_colon_headings"][0], "请求入口")

    def test_body_question_paragraph_ratio_counts_body_questions_only(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "开篇里有问题？但它不算正文。"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "第一段正文有问题？"},
            {"tag": "p", "text": "第二段正文是机制解释。"},
            {"tag": "h3", "text": "State"},
            {"tag": "p", "text": "第三段正文也在追问吗？"},
            {"tag": "p", "text": "第四段正文给出答案。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["body_question_paragraph_ratio"], 0.5)
        self.assertEqual(
            result["body_question_contexts"],
            [
                {
                    "heading": "Runtime",
                    "text": "第一段正文有问题？",
                },
                {
                    "heading": "State",
                    "text": "第三段正文也在追问吗？",
                },
            ],
        )

    def test_compare_flags_low_body_question_paragraph_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "这里只解释机制。"},
                {"tag": "p", "text": "下一段继续解释机制。"},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "这里为什么要这么设计？"},
                {"tag": "p", "text": "答案落在状态边界里。"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("body_question_paragraph_ratio", result["misses"])
        warnings = [
            warning
            for warning in result["median_drift_warnings"]
            if warning["key"] == "body_question_paragraph_ratio"
        ]
        self.assertTrue(warnings)
        self.assertEqual(
            warnings[0]["body_question_section_hits"][0]["heading"],
            "Runtime",
        )

    def test_example_paragraph_ratio_counts_example_and_analogy_markers(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "比如一次研究里图表失败，责任应该留在图表边界。"},
            {"tag": "p", "text": "可以把状态字段理解成几个 Agent 之间的交接单。"},
            {"tag": "p", "text": "这一段只是普通机制解释。"},
            {"tag": "h2", "text": "Failure"},
            {"tag": "p", "text": "假设资料不足，系统要回到搜索阶段。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["example_paragraph_ratio"], 0.75)
        self.assertEqual(result["example_paragraph_contexts"][0]["heading"], "Runtime")
        self.assertEqual(
            result["example_section_hits"][0],
            {
                "heading": "Runtime",
                "example_paragraphs": 2,
                "paragraphs": 3,
                "ratio": 0.67,
            },
        )

    def test_compare_flags_low_example_paragraph_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "这里只解释机制。"},
                {"tag": "p", "text": "下一段继续解释机制。"},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "比如状态字段可以理解成任务交接单。"},
                {"tag": "p", "text": "假设失败发生，恢复路径应该分开。"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("example_paragraph_ratio", result["misses"])
        warnings = [
            warning
            for warning in result["median_drift_warnings"]
            if warning["key"] == "example_paragraph_ratio"
        ]
        self.assertTrue(warnings)
        self.assertEqual(warnings[0]["example_section_hits"][0]["heading"], "Runtime")

    def test_causal_marker_paragraph_ratio_counts_generic_causal_markers(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "关键是入口层不应该承担研究路线。"},
            {"tag": "p", "text": "因为状态字段已经提供了稳定交接，所以下游不用猜。"},
            {"tag": "p", "text": "这一段只是普通机制解释。"},
            {"tag": "p", "text": "因此失败可以回到对应阶段。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["causal_marker_paragraph_ratio"], 0.75)
        self.assertEqual(result["causal_marker_contexts"][0]["marker"], "关键是")

    def test_compare_flags_high_causal_marker_paragraph_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "关键是入口层只转发事件。"},
                {"tag": "p", "text": "因为状态字段稳定，所以协作可靠。"},
                {"tag": "p", "text": "因此失败路由不会混乱。"},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "入口层只负责把事件转给前端。"},
                {"tag": "p", "text": "状态字段提供稳定交接。"},
                {"tag": "p", "text": "失败路由回到对应阶段。"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("causal_marker_paragraph_ratio", result["misses"])
        warnings = [
            warning
            for warning in result["median_drift_warnings"]
            if warning["key"] == "causal_marker_paragraph_ratio"
        ]
        self.assertTrue(warnings)
        self.assertEqual(warnings[0]["causal_marker_contexts"][0]["marker"], "关键是")

    def test_median_drift_warnings_flags_excessive_question_headings(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("question_heading_ratio")
        candidate = {key: 0.4 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.4, "max": 0.8} for key in warning_keys
        }
        candidate["question_heading_ratio"] = 0.95
        candidate["question_headings"] = [
            "为什么要拆 Agent？",
            "状态为什么能传递？",
        ]
        reference_summary["question_heading_ratio"] = {
            "min": 0.25,
            "median": 0.45,
            "max": 0.8,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "question_heading_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["question_headings"][0], "为什么要拆 Agent？")

    def test_strong_emphasis_density_normalizes_by_paragraphs(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "One."},
            {"tag": "p", "text": "Two."},
            {"tag": "p", "text": "Three."},
            {"tag": "p", "text": "Four."},
        ]

        result = profile.profile_blocks(
            "sample",
            blocks,
            strong_emphasis_count=1,
            strong_emphasis_spans=["state boundary"],
        )

        self.assertEqual(result["strong_emphasis_density"], 25.0)

    def test_median_drift_warnings_flags_low_strong_emphasis_density(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("strong_emphasis_density")
        candidate = {key: 40.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 20.0, "median": 40.0, "max": 80.0}
            for key in warning_keys
        }
        candidate["strong_emphasis_density"] = 20.0
        candidate["top_strong_emphasis_spans"] = [
            {"text": "state boundary", "count": 1}
        ]
        reference_summary["strong_emphasis_density"] = {
            "min": 25.0,
            "median": 45.0,
            "max": 80.0,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "strong_emphasis_density"
            and warning["direction"] == "below_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["top_strong_emphasis_spans"][0]["text"],
            "state boundary",
        )

    def test_median_drift_warnings_flags_overdense_image_rich_sections(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("image_rich_section_ratio")
        candidate = {key: 0.5 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.5, "max": 1.0} for key in warning_keys
        }
        candidate["image_rich_section_ratio"] = 0.95
        candidate["image_section_counts"] = [
            {"heading": "Closing", "images": 2},
            {"heading": "Summary", "images": 2},
        ]
        reference_summary["image_rich_section_ratio"] = {
            "min": 0.5,
            "median": 0.7,
            "max": 0.86,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "image_rich_section_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["image_section_counts"][0]["heading"], "Closing")

    def test_h3_section_ratio_detects_uniform_subsection_coverage(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "One"},
            {"tag": "h3", "text": "A"},
            {"tag": "p", "text": "Body."},
            {"tag": "h2", "text": "Two"},
            {"tag": "h3", "text": "B"},
            {"tag": "p", "text": "Body."},
            {"tag": "h2", "text": "Three"},
            {"tag": "h3", "text": "C"},
            {"tag": "p", "text": "Body."},
            {"tag": "h2", "text": "Closing"},
            {"tag": "p", "text": "No local subsection here."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["h3_section_ratio"], 0.75)
        self.assertEqual(result["zero_h3_sections"], ["Closing"])

    def test_h3_section_ratio_compare_flags_only_out_of_range_uniformity(self) -> None:
        def blocks_with_subsections(active_sections: int) -> list[dict[str, str]]:
            blocks = [{"tag": "h1", "text": "Title"}]
            for index in range(10):
                blocks.append({"tag": "h2", "text": f"Section {index}"})
                blocks.append({"tag": "p", "text": "Lead paragraph."})
                if index < active_sections:
                    blocks.append({"tag": "h3", "text": f"Subsection {index}"})
                blocks.append({"tag": "p", "text": "Body paragraph."})
            return blocks

        candidate = profile.profile_blocks(
            "candidate",
            blocks_with_subsections(active_sections=9),
        )
        reference = profile.profile_blocks(
            "reference",
            blocks_with_subsections(active_sections=8),
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("h3_section_ratio", result["misses"])

    def test_thin_h2_lead_ratio_detects_empty_bridge_sentences(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Entry"},
            {"tag": "p", "text": "Next."},
            {"tag": "h2", "text": "Runtime"},
            {
                "tag": "p",
                "text": "This section explains why the runtime assembly matters.",
            },
            {"tag": "h2", "text": "State"},
            {"tag": "h3", "text": "Subsection without lead"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["thin_h2_lead_ratio"], 0.67)
        self.assertEqual(
            result["thin_h2_lead_contexts"],
            [
                {
                    "heading": "Entry",
                    "chars": 5,
                    "text": "Next.",
                },
                {
                    "heading": "State",
                    "chars": 0,
                    "text": "",
                },
            ],
        )

    def test_h2_image_tail_ratio_detects_sections_ending_with_images(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "The runtime flow needs one diagram."},
            {"tag": "img", "text": "runtime flow"},
            {"tag": "h2", "text": "State"},
            {"tag": "img", "text": "state handoff"},
            {"tag": "p", "text": "The paragraph after the image closes the section."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["h2_image_tail_ratio"], 0.5)
        self.assertEqual(
            result["h2_image_tail_contexts"],
            [
                {
                    "heading": "Runtime",
                    "image": "runtime flow",
                }
            ],
        )

    def test_median_drift_warnings_flags_high_h2_image_tail_ratio(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("h2_image_tail_ratio")
        candidate = {key: 0.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.0, "max": 0.0}
            for key in warning_keys
        }
        candidate["h2_image_tail_ratio"] = 0.2
        candidate["h2_image_tail_contexts"] = [
            {"heading": "Frontend events", "image": "state-event-contract"}
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "h2_image_tail_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["h2_image_tail_contexts"][0]["heading"],
            "Frontend events",
        )

    def test_adjacent_image_pair_ratio_detects_stacked_visuals(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "The runtime needs a visual walk-through."},
            {"tag": "img", "text": "flow a"},
            {"tag": "img", "text": "flow b"},
            {"tag": "img", "text": "flow c"},
            {"tag": "p", "text": "The paragraph after the visual run explains it."},
            {"tag": "h2", "text": "State"},
            {"tag": "img", "text": "state handoff"},
            {"tag": "p", "text": "This one is not stacked."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["adjacent_image_pair_ratio"], 0.5)
        self.assertEqual(
            result["adjacent_image_run_contexts"],
            [
                {
                    "heading": "Runtime",
                    "length": 3,
                    "images": ["flow a", "flow b", "flow c"],
                }
            ],
        )

    def test_median_drift_warnings_flags_adjacent_image_pairs(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("adjacent_image_pair_ratio")
        candidate = {key: 0.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.0, "max": 0.0}
            for key in warning_keys
        }
        candidate["adjacent_image_pair_ratio"] = 0.2
        candidate["adjacent_image_run_contexts"] = [
            {"heading": "Runtime flow", "length": 2, "images": ["a", "b"]}
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "adjacent_image_pair_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["adjacent_image_run_contexts"][0]["heading"],
            "Runtime flow",
        )

    def test_median_drift_warnings_flags_high_thin_h2_lead_ratio(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("thin_h2_lead_ratio")
        candidate = {key: 0.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.0, "max": 0.05}
            for key in warning_keys
        }
        candidate["thin_h2_lead_ratio"] = 0.25
        candidate["thin_h2_lead_contexts"] = [
            {"heading": "Runtime", "chars": 6, "text": "Next."}
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "thin_h2_lead_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["thin_h2_lead_contexts"][0]["heading"], "Runtime")

    def test_explicit_transition_density_counts_formulaic_guidance_phrases(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "真正关键的是状态边界。"},
            {"tag": "p", "text": "注意看这里的路由。"},
            {"tag": "p", "text": "换句话说，它不是角色表。"},
            {"tag": "p", "text": "普通段落。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["explicit_transition_density"], 75.0)
        self.assertIn(
            {"text": "真正关键", "count": 1},
            result["top_explicit_transition_phrases"],
        )
        self.assertEqual(
            result["explicit_transition_contexts"][0],
            {
                "phrase": "真正关键",
                "text": "真正关键的是状态边界。",
            },
        )

    def test_median_drift_warnings_exposes_explicit_transition_details(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("explicit_transition_density")
        candidate = {key: 2.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 2.0, "max": 4.0}
            for key in warning_keys
        }
        candidate["explicit_transition_density"] = 8.0
        candidate["top_explicit_transition_phrases"] = [
            {"text": "换句话说", "count": 3},
        ]
        candidate["explicit_transition_contexts"] = [
            {"phrase": "换句话说", "text": "换句话说，它不是角色表。"},
        ]
        reference_summary["explicit_transition_density"] = {
            "min": 1.0,
            "median": 4.0,
            "max": 6.0,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "explicit_transition_density"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["top_explicit_transition_phrases"],
            [{"text": "换句话说", "count": 3}],
        )
        self.assertEqual(
            matches[0]["explicit_transition_contexts"][0]["phrase"],
            "换句话说",
        )

    def test_max_h3_per_h2_detects_overloaded_major_sections(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Overloaded section"},
            {"tag": "h3", "text": "A"},
            {"tag": "h3", "text": "B"},
            {"tag": "h3", "text": "C"},
            {"tag": "h2", "text": "Balanced section"},
            {"tag": "h3", "text": "D"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["max_h3_per_h2"], 3)
        self.assertEqual(
            result["h3_dense_sections"],
            [{"heading": "Overloaded section", "h3": 3}],
        )

    def test_paragraphs_per_image_tracks_global_visual_density(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "One."},
            {"tag": "p", "text": "Two."},
            {"tag": "img", "text": "a"},
            {"tag": "p", "text": "Three."},
            {"tag": "p", "text": "Four."},
            {"tag": "img", "text": "b"},
            {"tag": "p", "text": "Five."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["paragraphs_per_image"], 2.5)

    def test_long_paragraph_gt180_ratio_detects_dense_paragraphs(self) -> None:
        long_text = "x" * 181
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": long_text},
            {"tag": "p", "text": "A compact paragraph."},
            {"tag": "p", "text": "Another compact paragraph."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["long_paragraph_gt180_ratio"], 0.33)
        self.assertEqual(
            result["long_paragraph_contexts"],
            [
                {
                    "heading": "Runtime",
                    "chars": 181,
                    "text": long_text,
                }
            ],
        )

    def test_compare_flags_long_paragraph_ratio_out_of_range(self) -> None:
        def blocks_with_long_paragraphs(count: int) -> list[dict[str, str]]:
            blocks = [{"tag": "h1", "text": "Title"}, {"tag": "h2", "text": "Runtime"}]
            for index in range(3):
                text = "x" * 181 if index < count else "A compact paragraph."
                blocks.append({"tag": "p", "text": text})
            return blocks

        candidate = profile.profile_blocks(
            "candidate",
            blocks_with_long_paragraphs(1),
        )
        reference = profile.profile_blocks(
            "reference",
            blocks_with_long_paragraphs(0),
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("long_paragraph_gt180_ratio", result["misses"])

    def test_short_paragraph_lt25_ratio_detects_complete_turns(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "This is the turn."},
            {"tag": "p", "text": "This paragraph is deliberately longer."},
            {"tag": "p", "text": "Another paragraph is also deliberately longer."},
            {"tag": "p", "text": "A final paragraph keeps the ratio stable."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["short_paragraph_lt25_ratio"], 0.25)
        self.assertEqual(
            result["short_paragraph_contexts"],
            [
                {
                    "heading": "Runtime",
                    "chars": 14,
                    "text": "This is the turn.",
                }
            ],
        )

    def test_compare_flags_low_short_paragraph_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "This paragraph is deliberately longer."},
                {"tag": "p", "text": "Another paragraph is also deliberately longer."},
                {"tag": "p", "text": "A final paragraph keeps the ratio stable."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "Short turn."},
                {"tag": "p", "text": "This paragraph is deliberately longer."},
                {"tag": "p", "text": "Another paragraph is also deliberately longer."},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("short_paragraph_lt25_ratio", result["misses"])

    def test_short_paragraph_ratio_is_not_limited_by_context_sample(self) -> None:
        blocks = [{"tag": "h1", "text": "Title"}, {"tag": "h2", "text": "Runtime"}]
        blocks.extend({"tag": "p", "text": "Short turn."} for _ in range(20))
        blocks.extend(
            {"tag": "p", "text": "This paragraph is deliberately longer."}
            for _ in range(20)
        )

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["short_paragraph_lt25_ratio"], 0.5)
        self.assertEqual(len(result["short_paragraph_contexts"]), 12)

    def test_compact_paragraph_lt35_ratio_detects_compact_turns(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "Compact bridge."},
            {"tag": "p", "text": "This paragraph lands just beyond compact."},
            {"tag": "p", "text": "Another paragraph is deliberately longer."},
            {"tag": "p", "text": "A final compact turn."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["compact_paragraph_lt35_ratio"], 0.5)
        self.assertEqual(
            result["compact_paragraph_contexts"],
            [
                {
                    "heading": "Runtime",
                    "chars": 14,
                    "text": "Compact bridge.",
                },
                {
                    "heading": "Runtime",
                    "chars": 18,
                    "text": "A final compact turn.",
                },
            ],
        )

    def test_compare_flags_low_compact_paragraph_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "This paragraph is deliberately longer."},
                {"tag": "p", "text": "Another paragraph is also deliberately longer."},
                {"tag": "p", "text": "A final paragraph keeps the ratio stable."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "Compact bridge."},
                {"tag": "p", "text": "This paragraph is deliberately longer."},
                {"tag": "p", "text": "Another paragraph is also deliberately longer."},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("compact_paragraph_lt35_ratio", result["misses"])

    def test_short_image_followup_ratio_counts_immediate_takeaways(self) -> None:
        long_followup = "This followup is deliberately long and caption-like."
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "The mechanism is introduced before the visual."},
            {"tag": "img", "text": "overview"},
            {"tag": "p", "text": "Short takeaway."},
            {"tag": "p", "text": "The longer explanation can continue after the turn."},
            {"tag": "img", "text": "state map"},
            {"tag": "p", "text": long_followup},
            {"tag": "img", "text": "tail visual"},
            {"tag": "h2", "text": "Next section"},
            {"tag": "p", "text": "Body paragraph."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["short_image_followup_ratio"], 0.33)
        self.assertEqual(
            result["long_image_followup_contexts"],
            [
                {
                    "image_index": 6,
                    "previous_heading": "Runtime",
                    "chars": len(profile.plain_paragraph_text(long_followup)),
                    "text": long_followup,
                }
            ],
        )

    def test_compare_flags_low_short_image_followup_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "img", "text": "overview"},
                {"tag": "p", "text": "This paragraph explains the diagram with a long caption-like turn."},
                {"tag": "img", "text": "state"},
                {"tag": "p", "text": "Another long image followup keeps the visual rhythm heavy."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "img", "text": "overview"},
                {"tag": "p", "text": "Short turn."},
                {"tag": "img", "text": "state"},
                {"tag": "p", "text": "Brief payoff."},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("short_image_followup_ratio", result["misses"])

    def test_opening_paragraphs_before_h2_counts_only_opening_prose(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "Opening one."},
            {"tag": "img", "text": ""},
            {"tag": "li", "text": "Opening list item."},
            {"tag": "p", "text": "Opening two."},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "Body paragraph."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["opening_paragraphs_before_h2"], 2)

    def test_compare_flags_opening_paragraphs_before_h2_out_of_range(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "p", "text": "Opening one."},
                {"tag": "p", "text": "Opening two."},
                {"tag": "p", "text": "Opening three."},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "Body paragraph."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "p", "text": "Opening one."},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "Body paragraph."},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("opening_paragraphs_before_h2", result["misses"])

    def test_max_links_per_h2_counts_section_link_concentration(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title", "links": 0},
            {"tag": "h2", "text": "Runtime", "links": 0},
            {"tag": "p", "text": "First source paragraph.", "links": 2},
            {"tag": "p", "text": "Second source paragraph.", "links": 1},
            {"tag": "h2", "text": "Failure", "links": 0},
            {"tag": "p", "text": "One source paragraph.", "links": 1},
        ]

        result = profile.profile_blocks("sample", blocks, link_count=4)

        self.assertEqual(result["max_links_per_h2"], 3)
        self.assertEqual(
            result["link_dense_sections"],
            [
                {
                    "heading": "Runtime",
                    "links": 3,
                },
                {
                    "heading": "Failure",
                    "links": 1,
                },
            ],
        )

    def test_profile_markdown_preserves_section_link_counts_from_raw_text(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            note_path = Path(directory) / "note.md"
            note_path.write_text(
                "\n".join(
                    [
                        "# Title",
                        "",
                        "## Runtime",
                        "",
                        "Read [one](one.md) and [two](two.md).",
                        "",
                        "![Diagram](assets/diagram.png)",
                        "",
                        "## Failure",
                        "",
                        "Read [three](three.md).",
                    ]
                ),
                encoding="utf-8",
            )

            result = profile.profile_markdown(note_path)

        self.assertEqual(result["link_count"], 3)
        self.assertEqual(result["max_links_per_h2"], 2)
        self.assertEqual(result["section_link_counts"], [2, 1])

    def test_compare_flags_max_links_per_h2_out_of_range(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title", "links": 0},
                {"tag": "h2", "text": "Runtime", "links": 0},
                {"tag": "p", "text": "Dense source paragraph.", "links": 4},
            ],
            link_count=4,
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title", "links": 0},
                {"tag": "h2", "text": "Runtime", "links": 0},
                {"tag": "p", "text": "Source paragraph.", "links": 2},
            ],
            link_count=2,
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("max_links_per_h2", result["misses"])

    def test_median_drift_warnings_flags_high_paragraphs_per_image(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("paragraphs_per_image")
        candidate = {key: 5 for key in warning_keys}
        reference_summary = {
            key: {"min": 0, "median": 5, "max": 10} for key in warning_keys
        }
        candidate["paragraphs_per_image"] = 7.2
        candidate["image_section_load"] = [
            {
                "heading": "Dense section",
                "paragraphs": 18,
                "images": 1,
                "h3": 2,
                "paragraphs_per_image": 18.0,
            }
        ]
        reference_summary["paragraphs_per_image"] = {
            "min": 4.8,
            "median": 6.0,
            "max": 6.8,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "paragraphs_per_image"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["image_section_load"][0]["heading"], "Dense section")

    def test_median_drift_warnings_flags_excessive_opening_questions(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        candidate = {key: 5 for key in warning_keys}
        reference_summary = {
            key: {"min": 0, "median": 5, "max": 10} for key in warning_keys
        }
        candidate["opening_questions"] = 16
        reference_summary["opening_questions"] = {
            "min": 2,
            "median": 10,
            "max": 12,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        self.assertTrue(
            [
                warning
                for warning in warnings
                if warning["key"] == "opening_questions"
                and warning["direction"] == "above_reference_median"
            ]
        )

    def test_opening_text_blocks_before_first_image_counts_intro_depth(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "Lead paragraph."},
            {"tag": "li", "text": "Reader question."},
            {"tag": "p", "text": "Second lead paragraph."},
            {"tag": "img", "text": "overview"},
            {"tag": "h2", "text": "First section"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["opening_text_blocks_before_first_image"], 3)

    def test_h2_direct_h3_ratio_detects_missing_section_lead_in(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "First section"},
            {"tag": "h3", "text": "Immediate subsection"},
            {"tag": "p", "text": "Body paragraph with enough context."},
            {"tag": "h2", "text": "Second section"},
            {"tag": "p", "text": "Lead paragraph before the subsection."},
            {"tag": "h3", "text": "Delayed subsection"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["h2_direct_h3_ratio"], 0.5)
        self.assertEqual(result["h2_direct_h3_sections"], ["First section"])

    def test_image_count_uniformity_detects_formulaic_section_visuals(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "One"},
            {"tag": "img", "text": "a"},
            {"tag": "img", "text": "b"},
            {"tag": "h2", "text": "Two"},
            {"tag": "img", "text": "c"},
            {"tag": "img", "text": "d"},
            {"tag": "h2", "text": "Three"},
            {"tag": "img", "text": "e"},
            {"tag": "img", "text": "f"},
            {"tag": "h2", "text": "Four"},
            {"tag": "img", "text": "g"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["dominant_image_count_section_ratio"], 0.75)
        self.assertEqual(result["two_image_section_ratio"], 0.75)
        self.assertEqual(result["dominant_image_count"], 2)
        self.assertEqual(result["dominant_image_count_sections"], ["One", "Two", "Three"])

    def test_code_explanation_ratio_counts_code_followed_by_text_before_break(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Mechanism"},
            {"tag": "p", "text": "The code below proves the branch."},
            {"tag": "pre", "text": "if ok: run()"},
            {"tag": "p", "text": "This immediately explains the branch payoff."},
            {"tag": "h3", "text": "Next mechanism"},
            {"tag": "pre", "text": "run_without_explanation()"},
            {"tag": "img", "text": "diagram"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["code_explanation_ratio"], 0.5)
        self.assertEqual(result["immediate_code_explanation_ratio"], 0.5)
        self.assertEqual(result["unexplained_code_blocks"], 1)

    def test_median_drift_warnings_flags_low_code_explanation_ratio(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("code_explanation_ratio")
        candidate = {key: 0.8 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.8, "max": 1.0} for key in warning_keys
        }
        candidate["code_explanation_ratio"] = 0.45
        candidate["unexplained_code_blocks"] = 3
        reference_summary["code_explanation_ratio"] = {
            "min": 0.9,
            "median": 1.0,
            "max": 1.0,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "code_explanation_ratio"
            and warning["direction"] == "below_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["unexplained_code_blocks"], 3)

    def test_code_section_depth_tracks_deepest_h2_source_cluster(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Entry path"},
            {"tag": "pre", "text": "route()"},
            {"tag": "p", "text": "Route explanation."},
            {"tag": "h2", "text": "State machine"},
            {"tag": "pre", "text": "phase = scout"},
            {"tag": "p", "text": "Phase explanation."},
            {"tag": "pre", "text": "phase = writer"},
            {"tag": "p", "text": "Writer explanation."},
            {"tag": "pre", "text": "phase = critic"},
            {"tag": "p", "text": "Critic explanation."},
            {"tag": "h2", "text": "Closing"},
            {"tag": "p", "text": "No source block here."},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["max_code_blocks_per_h2"], 3)
        self.assertEqual(
            result["code_section_counts"],
            [
                {"heading": "Entry path", "code_blocks": 1},
                {"heading": "State machine", "code_blocks": 3},
                {"heading": "Closing", "code_blocks": 0},
            ],
        )
        self.assertEqual(
            result["code_dense_sections"],
            [{"heading": "State machine", "code_blocks": 3}],
        )

    def test_median_drift_warnings_flags_shallow_code_section_depth(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("max_code_blocks_per_h2")
        candidate = {key: 3 for key in warning_keys}
        reference_summary = {
            key: {"min": 1, "median": 3, "max": 7} for key in warning_keys
        }
        candidate["max_code_blocks_per_h2"] = 2
        candidate["code_dense_sections"] = [
            {"heading": "State path", "code_blocks": 2},
        ]
        candidate["code_section_counts"] = [
            {"heading": "Entry", "code_blocks": 1},
            {"heading": "State path", "code_blocks": 2},
        ]
        reference_summary["max_code_blocks_per_h2"] = {
            "min": 2,
            "median": 5,
            "max": 12,
        }

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "max_code_blocks_per_h2"
            and warning["direction"] == "below_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(matches[0]["code_dense_sections"][0]["heading"], "State path")

    def test_strong_question_chain_counts_multi_question_bold_spans(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "p", "text": "Lead paragraph."},
        ]
        span = "请求进来后，谁接住？状态为什么能传递？失败以后回哪一段？"

        result = profile.profile_blocks(
            "sample",
            blocks,
            strong_emphasis_count=2,
            strong_emphasis_spans=[
                "单个问题为什么保留？",
                span,
            ],
        )

        self.assertEqual(result["strong_question_chain_count"], 1)
        self.assertEqual(
            result["strong_question_chain_spans"],
            [
                {
                    "text": span,
                    "question_marks": 3,
                    "chars": len(span),
                }
            ],
        )

    def test_median_drift_warnings_flags_strong_question_chain_count(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("strong_question_chain_count")
        candidate = {key: 0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0, "median": 0, "max": 1} for key in warning_keys
        }
        candidate["strong_question_chain_count"] = 1
        candidate["strong_question_chain_spans"] = [
            {
                "text": "谁接住？状态为什么能传递？失败以后回哪一段？",
                "question_marks": 3,
                "chars": 25,
            }
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "strong_question_chain_count"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["strong_question_chain_spans"][0]["question_marks"],
            3,
        )

    def test_code_locator_comment_ratio_counts_first_line_source_locators(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Entry"},
            {"tag": "pre", "text": "```python\n# backend/app/router.py\nrun()\n```"},
            {"tag": "h2", "text": "State"},
            {"tag": "pre", "text": "```python\nstate['phase'] = 'done'\n```"},
            {"tag": "h2", "text": "Tool"},
            {
                "tag": "pre",
                "text": "// src/tools/AgentTool.tsx:72\nfunction run() {}",
            },
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["code_locator_comment_ratio"], 0.67)
        self.assertEqual(result["code_locator_comment_count"], 2)
        self.assertEqual(
            result["code_locator_comments"][0],
            {
                "index": 2,
                "first_line": "# backend/app/router.py",
                "previous_heading": "Entry",
            },
        )
        self.assertEqual(
            result["missing_code_locator_blocks"],
            [
                {
                    "index": 4,
                    "first_line": "state['phase'] = 'done'",
                    "previous_heading": "State",
                }
            ],
        )

    def test_median_drift_warnings_flags_low_code_locator_comment_ratio(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("code_locator_comment_ratio")
        candidate = {key: 0.8 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.8, "max": 1.0}
            for key in warning_keys
        }
        candidate["code_locator_comment_ratio"] = 0.0
        candidate["missing_code_locator_blocks"] = [
            {
                "index": 2,
                "first_line": "class ResearchState(TypedDict):",
                "previous_heading": "State",
            }
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "code_locator_comment_ratio"
            and warning["direction"] == "below_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["missing_code_locator_blocks"][0]["previous_heading"],
            "State",
        )

    def test_compare_flags_high_code_locator_comment_ratio_out_of_range(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "pre", "text": "# backend/app/router.py\nroute()"},
                {"tag": "p", "text": "Route explanation."},
                {"tag": "pre", "text": "# backend/app/state.py\nstate = {}"},
                {"tag": "p", "text": "State explanation."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "pre", "text": "route()"},
                {"tag": "p", "text": "Route explanation."},
                {"tag": "pre", "text": "state = {}"},
                {"tag": "p", "text": "State explanation."},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("code_locator_comment_ratio", result["misses"])

    def test_inline_code_repeat_extra_ratio_counts_repeated_spans(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Flow"},
            {"tag": "p", "text": "The flow repeats several source anchors."},
        ]

        result = profile.profile_blocks(
            "sample",
            blocks,
            inline_code_count=6,
            inline_code_spans=[
                "phase",
                "phase",
                "_run()",
                "_run()",
                "_run()",
                "unique",
            ],
        )

        self.assertEqual(result["inline_code_repeat_extra_ratio"], 0.5)
        self.assertEqual(
            result["repeated_inline_code_spans"],
            [
                {"text": "_run()", "count": 3, "extra": 2},
                {"text": "phase", "count": 2, "extra": 1},
            ],
        )

    def test_median_drift_warnings_flags_high_inline_code_repeat_extra_ratio(
        self,
    ) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("inline_code_repeat_extra_ratio")
        candidate = {key: 0.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.0, "max": 0.1}
            for key in warning_keys
        }
        candidate["inline_code_repeat_extra_ratio"] = 0.4
        candidate["repeated_inline_code_spans"] = [
            {"text": "_run()", "count": 3, "extra": 2}
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "inline_code_repeat_extra_ratio"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["repeated_inline_code_spans"][0]["text"],
            "_run()",
        )

    def test_reader_address_density_counts_reader_facing_turns(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "我们先看状态怎么流动。"},
            {"tag": "p", "text": "你会发现边界不在角色名里。"},
            {"tag": "p", "text": "读者真正要抓的是字段协议。"},
            {"tag": "p", "text": "普通说明段落。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["reader_address_density"], 75.0)
        self.assertEqual(
            result["reader_address_section_hits"],
            [
                {
                    "heading": "Runtime",
                    "reader_address_hits": 3,
                    "paragraphs": 4,
                }
            ],
        )

    def test_compare_flags_low_reader_address_density(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "The system explains state flow."},
                {"tag": "p", "text": "The boundary stays in fields."},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "我们先看状态。"},
                {"tag": "p", "text": "你会发现边界在字段里。"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("reader_address_density", result["misses"])

    def test_ascii_identifier_density_counts_source_tokens_in_prose(self) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {
                "tag": "p",
                "text": "DeepResearchGraph.init() 会注册：DeepScout、DataAnalyst。",
            },
            {"tag": "pre", "text": "def ignored_source_block():\n    return state"},
            {"tag": "p", "text": "下一段只讲中文机制。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["ascii_identifier_density"], 200.0)
        self.assertEqual(
            result["top_ascii_identifiers"][0],
            {"text": "DeepResearchGraph", "count": 1},
        )
        self.assertEqual(
            result["ascii_identifier_contexts"][0]["tokens"],
            ["DeepResearchGraph", "init", "DeepScout", "DataAnalyst"],
        )

    def test_median_drift_warnings_exposes_ascii_identifier_contexts(self) -> None:
        warning_keys = set(profile.BELOW_MEDIAN_WARNING_KEYS) | set(
            profile.ABOVE_MEDIAN_WARNING_KEYS
        )
        warning_keys.add("ascii_identifier_density")
        candidate = {key: 0.0 for key in warning_keys}
        reference_summary = {
            key: {"min": 0.0, "median": 0.0, "max": 1.0}
            for key in warning_keys
        }
        candidate["ascii_identifier_density"] = 8.0
        candidate["top_ascii_identifiers"] = [{"text": "ResearchState", "count": 3}]
        candidate["ascii_identifier_contexts"] = [
            {
                "tokens": ["ResearchState", "draft_sections", "final_report"],
                "text": "ResearchState, draft_sections, final_report都挤在一句话里。",
            }
        ]

        warnings = profile.median_drift_warnings(candidate, reference_summary, {})

        matches = [
            warning
            for warning in warnings
            if warning["key"] == "ascii_identifier_density"
            and warning["direction"] == "above_reference_median"
        ]
        self.assertTrue(matches)
        self.assertEqual(
            matches[0]["top_ascii_identifiers"][0]["text"],
            "ResearchState",
        )
        self.assertEqual(
            matches[0]["ascii_identifier_contexts"][0]["tokens"],
            ["ResearchState", "draft_sections", "final_report"],
        )

    def test_reader_address_starter_ratio_counts_formulaic_paragraph_openers(
        self,
    ) -> None:
        blocks = [
            {"tag": "h1", "text": "Title"},
            {"tag": "h2", "text": "Runtime"},
            {"tag": "p", "text": "我们先看状态怎么流动。"},
            {"tag": "p", "text": "你会发现边界不在角色名里。"},
            {"tag": "p", "text": "读者真正要抓的是字段协议。"},
            {"tag": "p", "text": "普通说明段落。"},
        ]

        result = profile.profile_blocks("sample", blocks)

        self.assertEqual(result["reader_address_starter_ratio"], 0.75)
        self.assertEqual(
            result["reader_address_starter_contexts"],
            [
                {
                    "heading": "Runtime",
                    "starter": "我们",
                    "text": "我们先看状态怎么流动。",
                },
                {
                    "heading": "Runtime",
                    "starter": "你",
                    "text": "你会发现边界不在角色名里。",
                },
                {
                    "heading": "Runtime",
                    "starter": "读者",
                    "text": "读者真正要抓的是字段协议。",
                },
            ],
        )

    def test_compare_flags_high_reader_address_starter_ratio(self) -> None:
        candidate = profile.profile_blocks(
            "candidate",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "我们先看状态。"},
                {"tag": "p", "text": "你会发现边界。"},
            ],
        )
        reference = profile.profile_blocks(
            "reference",
            [
                {"tag": "h1", "text": "Title"},
                {"tag": "h2", "text": "Runtime"},
                {"tag": "p", "text": "状态先流动。"},
                {"tag": "p", "text": "边界在字段里。"},
            ],
        )

        result = profile.compare(candidate, [reference])

        self.assertIn("reader_address_starter_ratio", result["misses"])
        warnings = [
            warning
            for warning in result["median_drift_warnings"]
            if warning["key"] == "reader_address_starter_ratio"
        ]
        self.assertTrue(warnings)
        self.assertEqual(
            warnings[0]["reader_address_starter_contexts"][0]["starter"],
            "我们",
        )


if __name__ == "__main__":
    unittest.main()
