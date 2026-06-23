from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_skill_file(*parts: str) -> str:
    return (ROOT.joinpath(*parts)).read_text(encoding="utf-8")


class VisualMixPolicyDocsTests(unittest.TestCase):
    def test_skill_workflow_requires_visual_mix_audit(self) -> None:
        skill = read_skill_file("SKILL.md")

        self.assertIn("视觉组合规划", skill)
        self.assertIn("scripts/audit_visual_mix.py", skill)
        self.assertIn("scripts/audit_image2_briefs.py", skill)

    def test_visual_guide_sets_image2_budget_and_baoyu_boundary(self) -> None:
        guide = read_skill_file("references", "visual-guide.md")

        self.assertIn("image2 raster", guide)
        self.assertIn("35%", guide)
        self.assertIn("baoyu", guide)
        self.assertIn("真实架构、调用链、状态机", guide)
        self.assertIn("image2 visual contract", guide)
        self.assertIn("cinematic 3D", guide)
        self.assertIn("generic robots", guide)
        self.assertIn("hand-drawn teaching illustration", guide)
        self.assertIn("empty PPT", guide)
        self.assertIn("visual_metaphor", guide)
        self.assertIn("scene_props", guide)

    def test_note_template_final_report_requires_visual_mix_numbers(self) -> None:
        template = read_skill_file("references", "note-template.md")

        self.assertIn("visual mix audit", template)
        self.assertIn("image2_raster / baoyu_diagram / unknown_or_external", template)
        self.assertIn("image2 brief audit", template)
        self.assertIn("assets/image2-briefs.json", template)

    def test_source_note_standard_names_visual_tool_mix_as_minimum_bar(self) -> None:
        standard = read_skill_file("references", "source-note-standard.md")

        self.assertIn("Visual tool mix", standard)
        self.assertIn("image2 raster", standard)
        self.assertIn("baoyu diagram", standard)


if __name__ == "__main__":
    unittest.main()
