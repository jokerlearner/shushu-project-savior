from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_image2_briefs.py"


def load_image2_brief_module():
    if not SCRIPT_PATH.exists():
        raise AssertionError(f"missing image2 brief audit script: {SCRIPT_PATH}")
    spec = importlib.util.spec_from_file_location("audit_image2_briefs", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class AuditImage2BriefsTests(unittest.TestCase):
    def test_passes_structured_light_infographic_brief(self) -> None:
        audit = load_image2_brief_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            note.write_text(
                "# Sample\n![六个 Agent 的责任分区](assets/image2-agent-split.png)",
                encoding="utf-8",
            )
            (assets / "image2-agent-split.png").write_bytes(b"image2")
            (assets / "image2-briefs.json").write_text(
                json.dumps(
                    {
                        "image2_briefs": [
                            {
                                "file": "assets/image2-agent-split.png",
                                "reader_question": "为什么不能只用一个 Agent？",
                                "title": "六个 Agent 的责任分区",
                                "visual_metaphor": "把六个 Agent 画成工作台上的交接卡和工具箱",
                                "narrative_template": "workbench with central helper scene",
                                "scene_props": [
                                    "helper character",
                                    "sticky notes",
                                    "code window",
                                    "toolbox",
                                ],
                                "layout": "before/after with 3 numbered panels",
                                "panels": ["单 Agent 拥堵", "字段接力", "失败可见"],
                                "labels": [
                                    "ChiefArchitect",
                                    "ResearchState.sections",
                                    "CodeWizard",
                                    "WriterCritic",
                                ],
                                "arrows_or_callouts": "numbered arrows show ownership handoff",
                                "source_anchors": [
                                    "agents/base.py",
                                    "ResearchState.sections",
                                    "ChiefArchitect",
                                ],
                                "teaching_elements": [
                                    "sticky notes",
                                    "speech bubbles",
                                    "check marks",
                                    "red crosses",
                                ],
                                "negative_prompt": (
                                    "no cinematic 3D, no sci-fi dashboard, no floating documents, "
                                    "no empty PPT cards, no watermark, no copied article image"
                                ),
                                "forbidden": [
                                    "cinematic 3D",
                                    "generic robots",
                                    "sci-fi dashboard",
                                    "empty PPT cards",
                                ],
                                "prompt": (
                                    "2D hand-drawn Chinese educational infographic, "
                                    "white background, workbench metaphor, helper character, "
                                    "sticky notes, speech bubbles, numbered panels, arrows, "
                                    "callouts, short Chinese labels for ChiefArchitect and ResearchState.sections"
                                ),
                            }
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            report = audit.audit_note(note)

        self.assertTrue(report["passed"], report)
        self.assertEqual(report["brief_count"], 1)
        self.assertEqual(report["failures"], [])

    def test_fails_generic_robot_scene_prompt(self) -> None:
        audit = load_image2_brief_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            note.write_text(
                "# Sample\n![抽象 AI 协作](assets/image2-generic-ai.png)",
                encoding="utf-8",
            )
            (assets / "image2-generic-ai.png").write_bytes(b"image2")
            (assets / "image2-briefs.json").write_text(
                json.dumps(
                    {
                        "image2_briefs": [
                            {
                                "file": "assets/image2-generic-ai.png",
                                "reader_question": "系统如何协作？",
                                "title": "AI 协作",
                                "layout": "scene",
                                "labels": ["AI", "data"],
                                "arrows_or_callouts": "",
                                "source_anchors": [],
                                "forbidden": [],
                                "prompt": (
                                    "cinematic 3D robot team in a futuristic sci-fi control room "
                                    "with glowing dashboards and floating documents"
                                ),
                            }
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            report = audit.audit_note(note)

        self.assertFalse(report["passed"])
        issues = report["failures"][0]["issues"]
        self.assertIn("insufficient_labels:2", issues)
        self.assertIn("missing_project_source_anchor", issues)
        self.assertTrue(
            any(issue.startswith("forbidden_generic_prompt_terms:") for issue in issues),
            issues,
        )

    def test_fails_empty_ppt_card_prompt_without_teaching_metaphor(self) -> None:
        audit = load_image2_brief_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            note.write_text(
                "# Sample\n![六个 Agent](assets/image2-empty-cards.png)",
                encoding="utf-8",
            )
            (assets / "image2-empty-cards.png").write_bytes(b"image2")
            (assets / "image2-briefs.json").write_text(
                json.dumps(
                    {
                        "image2_briefs": [
                            {
                                "file": "assets/image2-empty-cards.png",
                                "reader_question": "六个 Agent 如何协作？",
                                "title": "六个 Agent 协作",
                                "visual_metaphor": "",
                                "narrative_template": "three cards",
                                "scene_props": [],
                                "layout": "3-column card layout",
                                "panels": ["入口", "状态", "输出"],
                                "labels": ["Agent", "ResearchState", "SSE"],
                                "arrows_or_callouts": "left-to-right arrows",
                                "source_anchors": ["graph.py", "ResearchState"],
                                "teaching_elements": [],
                                "negative_prompt": "no 3D, no sci-fi",
                                "forbidden": ["3D", "sci-fi"],
                                "prompt": (
                                    "2D clean infographic, white background, three empty PPT cards, "
                                    "numbered panels, arrows, short labels"
                                ),
                            }
                        ]
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            report = audit.audit_note(note)

        self.assertFalse(report["passed"])
        issues = report["failures"][0]["issues"]
        self.assertIn("missing_concrete_visual_metaphor", issues)
        self.assertIn("missing_hand_drawn_teaching_elements", issues)
        self.assertIn("weak_negative_prompt", issues)

    def test_fails_when_manifest_missing_for_image2_assets(self) -> None:
        audit = load_image2_brief_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            note.write_text(
                "# Sample\n![开篇概念图](assets/image2-opening.png)",
                encoding="utf-8",
            )
            (assets / "image2-opening.png").write_bytes(b"image2")

            report = audit.audit_note(note)

        self.assertFalse(report["passed"])
        self.assertEqual(report["failures"][0]["issues"], ["missing_manifest"])


if __name__ == "__main__":
    unittest.main()
